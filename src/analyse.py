import argparse
import calendar
import csv
import hashlib
import json
from datetime import date
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
AS_OF = date(2026, 12, 2)
SERIES = {
    "lfs_month": ("u_rate", "lf", "lf_employed", "lf_unemployed"),
    "lfs_month_youth": ("u_rate_15_24", "u_rate_15_30", "unemployed_15_24", "unemployed_15_30"),
}


def read_series(path, required, cutoff=AS_OF):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not {"date", *required}.issubset(reader.fieldnames or []):
            raise ValueError(f"Missing required columns: {path.name}")
        records = []
        seen = set()
        for source in reader:
            observed = date.fromisoformat(source["date"])
            if observed.day != 1 or observed in seen:
                raise ValueError(f"Invalid or duplicate monthly date: {observed}")
            seen.add(observed)
            record = {"date": observed}
            for key in required:
                value = float(source[key])
                if not 0 <= value < float("inf"):
                    raise ValueError(f"Invalid value for {key}: {value}")
                if "rate" in key and value > 100:
                    raise ValueError(f"Rate exceeds 100: {key}")
                record[key] = value
            if observed <= cutoff:
                records.append(record)
    records.sort(key=lambda record: record["date"])
    if not records:
        raise ValueError(f"Empty series after date cutoff: {path.name}")
    for previous, current in zip(records, records[1:]):
        month_step = (current["date"].year - previous["date"].year) * 12
        month_step += current["date"].month - previous["date"].month
        if month_step != 1:
            raise ValueError(f"Missing monthly observation before {current['date']}")
    return records


def align_series(overall, youth):
    overall_index = {record["date"]: record for record in overall}
    youth_index = {record["date"]: record for record in youth}
    joined = []
    for observed in sorted(overall_index.keys() & youth_index.keys()):
        combined = {**overall_index[observed], **youth_index[observed]}
        combined["youth_total_gap_pp"] = round(combined["u_rate_15_24"] - combined["u_rate"], 6)
        joined.append(combined)
    if not joined:
        raise ValueError("No overlapping observations")
    return joined


def matched_half_year(rows, year):
    selected = [record for record in rows if record["date"].year == year and record["date"].month <= 6]
    if len(selected) != 6:
        raise ValueError(f"Expected all six January-June observations in {year}")
    return {
        "year": year,
        "months": len(selected),
        "overall_mean_rate": round(mean(record["u_rate"] for record in selected), 6),
        "youth_mean_rate": round(mean(record["u_rate_15_24"] for record in selected), 6),
        "mean_gap_pp": round(mean(record["youth_total_gap_pp"] for record in selected), 6),
    }


def serialise(value):
    if isinstance(value, date):
        return value.isoformat()
    raise TypeError(type(value).__name__)


def make_charts(joined, destination):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.dates as dates
    import matplotlib.pyplot as plot

    plot.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    figure, axis = plot.subplots(figsize=(8.5, 3.6))
    for field, label, colour in [("u_rate_15_24", "Youth, ages 15-24", "#007d87"), ("u_rate", "Overall, includes youth", "#233653")]:
        for start, end in [(date(2016, 1, 1), date(2023, 12, 1)), (date(2024, 1, 1), date(2024, 12, 1)), (date(2025, 1, 1), AS_OF)]:
            selected = [record for record in joined if start <= record["date"] <= end]
            axis.plot([record["date"] for record in selected], [record[field] for record in selected], color=colour, linewidth=2, label=label if start.year == 2016 else None)
    axis.axvspan(date(2024, 1, 1), date(2025, 1, 1), color="#ad7d24", alpha=0.12)
    axis.text(date(2024, 1, 1), 15.5, "Benchmark-date discrepancy: 2024 report / 2025 catalogue", fontsize=7.5, color="#765514", ha="right")
    axis.set(ylabel="Unemployment rate (%)", ylim=(0, 17), title="Youth unemployment remains above the national rate")
    axis.xaxis.set_major_locator(dates.YearLocator(2))
    axis.xaxis.set_major_formatter(dates.DateFormatter("%Y"))
    axis.grid(axis="y", alpha=0.15)
    axis.legend(frameon=False, loc="upper left")
    figure.tight_layout()
    figure.savefig(destination / "unemployment-rates.png", dpi=180)
    figure.savefig(destination / "unemployment-rates.svg")
    plot.close(figure)

    recent = [record for record in joined if record["date"].year in (2025, 2026) and record["date"].month <= 6]
    figure, axis = plot.subplots(figsize=(8.5, 3.3))
    for year, colour in [(2025, "#a4b3bf"), (2026, "#007d87")]:
        selected = [record for record in recent if record["date"].year == year]
        axis.plot([record["date"].month for record in selected], [record["youth_total_gap_pp"] for record in selected], marker="o", color=colour, label=str(year), linewidth=2)
    axis.set(xticks=range(1, 7), xticklabels=list(calendar.month_abbr)[1:7], ylabel="Youth minus overall rate (percentage points)", title="Compare the same six months, not unequal calendar windows", ylim=(0, 9))
    axis.legend(frameon=False)
    axis.grid(axis="y", alpha=0.15)
    figure.tight_layout()
    figure.savefig(destination / "matched-month-gap.png", dpi=180)
    figure.savefig(destination / "matched-month-gap.svg")
    plot.close(figure)


def main():
    parser = argparse.ArgumentParser(description="Reproduce the frozen 2 December 2026 public-data brief")
    parser.add_argument("--no-charts", action="store_true")
    options = parser.parse_args()
    manifest = json.loads((ROOT / "data/manifest.json").read_text())
    datasets = {}
    for name, columns in SERIES.items():
        path = ROOT / "data/raw" / f"{name}.csv"
        checksum = hashlib.sha256(path.read_bytes()).hexdigest()
        if checksum != manifest["datasets"][name]["sha256"]:
            raise ValueError(f"Snapshot checksum mismatch: {name}; use a new versioned snapshot for updates")
        datasets[name] = read_series(path, columns)
    overall = datasets["lfs_month"]
    youth = datasets["lfs_month_youth"]
    for record in overall:
        if abs(record["lf"] - record["lf_employed"] - record["lf_unemployed"]) > 0.151:
            raise ValueError("Labour-force components do not reconcile within rounding tolerance")
        if abs(100 * record["lf_unemployed"] / record["lf"] - record["u_rate"]) > 0.061:
            raise ValueError("Overall published rate does not reconcile within rounding tolerance")
    joined = align_series(overall, youth)
    latest = joined[-1]
    prior = next(record for record in joined if record["date"] == date(latest["date"].year - 1, latest["date"].month, 1))
    output = ROOT / "outputs"
    output.mkdir(exist_ok=True)
    summary = {
        "as_of": AS_OF,
        "method": "Descriptive complete-case monthly alignment; no causal AI estimate",
        "overall_latest": overall[-1],
        "youth_latest": youth[-1],
        "latest_common": latest,
        "prior_year_same_month": prior,
        "aligned_months": len(joined),
        "overall_months": len(overall),
        "youth_months": len(youth),
        "source_tail_difference_months": (overall[-1]["date"].year - youth[-1]["date"].year) * 12 + overall[-1]["date"].month - youth[-1]["date"].month,
        "half_years": [matched_half_year(joined, year) for year in (2025, 2026)],
        "gap_sensitivity_15_30_pp": round(latest["u_rate_15_30"] - latest["u_rate"], 6),
        "snapshot_sha256": {name: manifest["datasets"][name]["sha256"] for name in SERIES},
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2, default=serialise) + "\n")
    with (output / "aligned_monthly.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(latest))
        writer.writeheader()
        writer.writerows(joined)
    if not options.no_charts:
        destination = output / "figures"
        destination.mkdir(exist_ok=True)
        make_charts(joined, destination)
    print(json.dumps(summary, indent=2, default=serialise))


if __name__ == "__main__":
    main()
