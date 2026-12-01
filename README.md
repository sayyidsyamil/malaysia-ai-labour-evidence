# Malaysia AI and labour: evidence before attribution

Reproducible public-data research and two **AI-assisted working drafts** for author review. Prepared on **2 December 2026**. This is an independent application portfolio, not KRI- or DOSM-endorsed research, an actual KRI assessment, or a submitted application.

## Start here

- [Empirical policy brief](docs/sample-1-policy-brief.md): what matched Malaysian youth and overall unemployment can and cannot establish about AI disruption. [Four-page PDF](output/pdf/sample-1-policy-brief.pdf).
- [Technical translation memo](docs/sample-2-technical-memo.md): simulation, validation and evaluation choices before funding an SME AI pilot. [Two-page PDF](output/pdf/sample-2-technical-memo.pdf). No original simulation was run.
- [Source and requirements audit](docs/evidence-audit.md), [memo references](docs/sample-2-sources.md) and [independent numerical review](docs/analysis-review.md).
- [Authorship and review status](AUTHORSHIP.md). These drafts are not represented as qualifying sole-authored samples.

## The result, not an AI-effect estimate

In the frozen raw files, the overall series ends in September 2026 and the youth series in June 2026. The latest common month is **June 2026**: youth unemployment, ages 15-24, is **10.2%**, overall unemployment **3.0%**, and the youth-total difference **7.2 percentage points**. The total includes youth. It is not an independent control group.

The June gap is unchanged from June 2025. Comparing equal January-June windows gives mean gaps of 7.27 pp in 2025 and 7.25 pp in 2026. These means average rounded monthly rates; they are not pooled unemployment rates or statistically significant effect estimates. Neither file measures AI exposure or adoption. Stable aggregate unemployment does not prove zero AI impact.

## Reproduce offline after installation

Requires Python 3.12 or newer. The numerical analysis uses only the standard library; plotting and PDF rendering use the pinned dependencies.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m unittest discover -s tests -v
python src/analyse.py
python src/build_documents.py
```

To reproduce only the numerical tables without third-party packages:

```sh
python3 src/analyse.py --no-charts
```

The pipeline validates frozen-input SHA-256 hashes, checks required fields, unique consecutive monthly dates, finite nonnegative values, rate bounds, and principal labour-force arithmetic. It inner-joins on month without interpolation or forward-fill. Missing monthly observations fail loudly rather than being silently dropped. Read the analysis review for independent recomputation and test results.

The two charts are explanatory, not causal. They separate historical series around **both disputed benchmark boundaries**. The catalogues say 2025; the detailed January 2026 report says January 2024. This discrepancy is documented, not numerically repaired. The 2025-2026 comparison is after either date, but survey revisions and rounding remain limitations.

There is also a concrete historical-value disagreement: the January 2026 report's Table C3 gives April 2025 youth unemployment as 10.3%, versus 10.4% in the frozen CSV. Its January-June 2025 youth mean is 10.27%, versus 10.35% in the CSV. This source-vintage sensitivity is unresolved: the near-zero change in the CSV gap is not established across vintages. Do not mix report rows with CSV rows or treat checksum verification as source reconciliation. See the independent review for exact fields and the report URL.

## Data provenance and updates

- DOSM [principal monthly catalogue](https://open.dosm.gov.my/data-catalogue/lfs_month) and [CSV](https://storage.dosm.gov.my/labour/lfs_month.csv).
- DOSM [youth monthly catalogue](https://open.dosm.gov.my/data-catalogue/lfs_month_youth) and [CSV](https://storage.dosm.gov.my/labour/lfs_month_youth.csv).
- [Frozen manifest](data/manifest.json): retrieval timestamp, source URLs, row counts, observation endpoints and byte checksums. Data: Department of Statistics Malaysia, via OpenDOSM, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Calculations and charts are derived here; DOSM has not endorsed them. Count units are thousands of persons.

`python src/download_data.py` downloads a **separate timestamped snapshot** under `data/refresh/`. It does not overwrite frozen inputs or refresh the dated briefs. A newer source is a new vintage: inspect it, update the analysis cutoff and manifest deliberately, rerun the checks, and revise every affected statement. The saved CSVs capture the version retrieved on 2 December 2026, not the original release vintage of every historical month.

## Deliberate omissions

No made-up adoption score, regression on an arbitrary AI launch date, causal language, inferred adult rate, invented simulation outputs or proprietary employer material. No personal CV, transcript, employer code or job correspondence is included. The two-page memo is a method proposal, not an original measured technical result; the empirical brief supplies the actual reproducible result. Public data cannot answer every policy question.

## Layout

`data/raw/` holds the frozen attributed public CSVs. `src/` holds download, analysis and document-build scripts. `tests/` holds validation tests. `outputs/` holds machine-readable results and charts. `docs/` holds editable drafts and evidence audits. `output/pdf/` holds review PDFs. PDF pagination is checked automatically; rendered pages are visually inspected before delivery.
