# Independent analysis review

Reviewed on **2 December 2026**, against the frozen CSVs, manifest, analysis code, tests and summary. A final read-only consistency pass also covered the newly available README, empirical brief and revised chart source/SVG. Only this review was authored by the verification worker; no analysis, raw data or other documents were edited, and no commit or push was performed.

## Verdict

**Numerical reproduction: PASS. Unit tests: 8 passed, 0 failed. Final brief/README arithmetic and methodological wording: PASS. Source-vintage reconciliation: unresolved discrepancy requiring explicit disclosure.**

The frozen-data calculations are correct. In particular, the January-June mean youth-total gap changes by **-0.016667 percentage points**, not -0.02 exactly, not -0.15, and not -0.016667 percent. The brief's approximate -0.02 pp description is appropriate. Do not describe the source tables as fully reconciled: specific historical youth observations differ between the frozen/current CSV and an official monthly report, as detailed below.

## Independent numerical checks

Calculations used Python standard-library `csv`, `decimal`, `statistics`, `datetime`, `hashlib` and `json`, without importing `src.analyse`. Decimal arithmetic was applied to the original CSV strings. The requested unit-test run separately imports production functions, as expected.

| Check | Independently verified result |
| --- | --- |
| Overall coverage | 201 consecutive unique months, January 2010-September 2026 |
| Youth coverage | 126 consecutive unique months, January 2016-June 2026 |
| Inner-joined coverage | 126 months, January 2016-June 2026 |
| Difference between latest reference months | 3 months; not a measured release delay |
| Latest overall observation | September 2026: 2.9%; labour force 17,402.7 thousand; employed 16,889.5 thousand; unemployed 513.2 thousand |
| Latest common observation | June 2026: youth ages 15-24 10.2%, overall 3.0%, difference 7.2 pp |
| Latest common counts | Overall labour force 17,344.9 thousand; employed 16,827.1 thousand; unemployed 517.8 thousand; youth unemployed ages 15-24 292.2 thousand |
| Matched prior-year observation | June 2025: youth 10.2%, overall 3.0%, difference 7.2 pp |
| Matched June gap change | 0.0 pp at published precision |
| Broader youth definition | June 2026 ages 15-30 rate 6.3%; youth-total gap 3.3 pp; unemployed 400.8 thousand |
| June youth unemployed count change | 292.2 - 297.5 = -5.3 thousand, ages 15-24 |

All numeric fields in `outputs/summary.json` match independent recomputation, including both latest observations, both matched-month records, all coverage counts, age-definition sensitivity and the six-decimal half-year results. All dates precede the review cutoff. First-of-month dates denote reference months, not a daily reading or the publication date.

### Equal January-June windows

| Quantity | 2025 | 2026 | Change, 2026 minus 2025 |
| --- | --- | --- | --- |
| Mean published overall rate (%) | 3.083333 | 2.950000 | -0.133333 pp |
| Mean published youth rate, ages 15-24 (%) | 10.350000 | 10.200000 | -0.150000 pp |
| Mean monthly youth-total gap (pp) | 7.266667 | 7.250000 | **-0.016667 pp** |

The exact gap change before six-decimal rounding is **-1/60 pp = -0.016666666... pp**. Subtracting the six-decimal values stored in the summary yields -0.016667 pp. The result should not be reconstructed from the two-decimal display values 7.27 and 7.25 and then presented as exact.

The monthly gaps are 7.2, 7.2, 7.3, 7.3, 7.4, 7.2 pp in 2025 and 7.3, 7.3, 7.3, 7.2, 7.2, 7.2 pp in 2026. The comparison uses the same six calendar months in each year, not a full year against a partial year.

These are equally weighted means of six rounded monthly rates. They are **not pooled half-year unemployment rates**. For example, independently calculating `100 * sum(lf_unemployed) / sum(lf)` gives overall person-month pooled ratios of approximately **3.074058% in 2025** and **2.953159% in 2026**, distinct from the reported monthly means. These count-based ratios also inherit rounding and are not asserted to be official half-year survey estimates. Compatible youth labour-force denominators are absent; no pooled youth rate was inferred from rounded rates/counts.

### Integrity and arithmetic

- Both frozen files match their manifest SHA-256 digests: overall `bf281b1529cbbafd175e9bd7dd696fea67a215db10b70e53f8f169d3e8b0811f`; youth `cd46cb132fdeaf6703f143924c5b9283df55db318dc75722f0578b8a88d588c5`.
- Additional read-only downloads of both official CSV endpoints on 2 December 2026 matched those same digests. The historical report discrepancy below is therefore not evidence of local file alteration.
- Manifest row counts and first/latest observations match the actual files. Dates are sorted, unique, consecutive and within the cutoff. Numeric fields are finite and nonnegative.
- The largest overall component discrepancy, `abs(lf - lf_employed - lf_unemployed)`, is **0.1 thousand**. The largest absolute published-rate versus count-implied-rate difference is approximately **0.054764 pp**. Both satisfy the script's explicit tolerances of 0.151 thousand and 0.061 pp.
- Rates published to one decimal place cannot support interpreting six-decimal calculations as six-decimal measurement accuracy. Independent rounding can produce small component discrepancies. No standard errors, confidence intervals or statistical-significance estimates were manufactured.
- The retrieval timestamp, 1 December 2026 at 16:18:29 UTC, falls on **2 December 2026 in Malaysia (UTC+8)**; the README's local retrieval date is consistent.

## Source and revision findings

### Outstanding: concrete historical youth-table disagreement

The official **Labour Force Statistics, January 2026**, Table C3, printed page 40 / PDF page 64, differs from the frozen youth CSV for several 2025 observations. Examples read directly from that PDF:

| Reference month / field | Frozen CSV, also matching live endpoint | January 2026 report, Table C3 |
| --- | --- | --- |
| January 2025, unemployed ages 15-24, thousands | 295.1 | 299.3 |
| March 2025, unemployment rate ages 15-24 (%) | 10.4 | 10.3 |
| April 2025, unemployment rate ages 15-24 (%) | 10.4 | 10.3 |
| May 2025, unemployment rate ages 15-24 (%) | 10.5 | 10.2 |

The report's six January-June 2025 youth rates average **10.266667%**, rather than the CSV's **10.350000%**. This is not an analysis-code error, and the review does not establish which vintage is preferable or why the values differ. It does establish a substantive, observable source-vintage disagreement beyond a generic rounding caveat. Do not replace individual rows, mix report and CSV vintages, or substitute a report-derived youth mean into the frozen-data gap calculation. Preserve the reported CSV result with a specific discrepancy disclosure; reconcile/reissue deliberately if a different source vintage is chosen. The README and brief already identify the frozen CSV basis and general revision risk, but they do not yet identify these concrete value differences.

Source inspected in memory using `urllib.request` and `pdftotext`, without writing a downloaded PDF into the repository:

`https://storage.dosm.gov.my/labour/lfs_month_2026-01_en.pdf`

### Benchmark conflict: final chart treatment accepted

Both OpenDOSM catalogue caveats put the 2010-to-2020 Census-reference transition at **2025**. The January 2026 report instead states **January 2024 onward** in Table C, printed page 29 / PDF page 53, and Table C3, printed page 40 / PDF page 64. The report also notes December 2025 revisions using newer population estimates and projections for 2026. A frozen checksum records the retrieved bytes, not the original release vintage of every historical observation.

The initial single January 2025 benchmark marker was superseded during this review. Final `src/analyse.py` segments the series at both January 2024 and January 2025, shades the intervening interval, and labels the documentation discrepancy; the generated SVG contains the revised label. The final brief and README disclose the disagreement. This resolves the earlier misleading single-boundary presentation. No numerical benchmark correction or splice was applied. The 2025-2026 comparison is after either claimed Census boundary, but this does not resolve the separate historical-value disagreement above or remove population-estimate revisions.

Catalogue sources:

- `https://open.dosm.gov.my/data-catalogue/lfs_month`
- `https://open.dosm.gov.my/data-catalogue/lfs_month_youth`

## Interpretation and final document consistency

- **No seasonality correction:** the analysis does not perform seasonal adjustment, detrending or smoothing. Matching January-June reduces unequal calendar composition; it does not eliminate seasonality, business-cycle effects or survey revisions. The final brief states this correctly.
- **Overlapping populations:** overall unemployment includes youth. The gap is youth minus total, not youth minus adult, and total is not an untreated control. The broader ages 15-30 population also overlaps. The final labels and text are appropriate.
- **No AI-effect identification:** the CSVs contain no adoption or exposure variable and no identifying counterfactual. Stable aggregates neither establish nor exclude an AI effect. The brief and README preserve this distinction.
- **Reference-period alignment:** no June youth versus September overall subtraction or youth forward-fill occurs. Latest standalone overall figures remain separate from matched-month figures.
- **Final brief/README:** displayed June values, source coverage, half-year means, approximate -0.02 pp change and 15-30 sensitivity match the frozen-data result. The brief correctly says rounded monthly means, not pooled rates, and makes no statistical-significance claim. The final outstanding request is the concrete source-vintage disclosure above, not a change to the arithmetic.
- Both PNG charts were visually inspected before the final benchmark revision; the matched-month plot was legible and matched the recomputed sequences. The revised benchmark source and SVG label were then checked. This review does not claim final PDF layout verification or assess unfinished document-build work.

## Requested test run

Command, rerun after the final chart-code revision:

```sh
.venv/bin/python -m unittest discover -s tests -v
```

**Result: 8 tests passed in 0.002 seconds; no failures or errors.** Covered cases: duplicate months, missing months, NaN rejection, required-column validation, future cutoff, no forward-fill, incomplete half-year rejection and a constant-valued mean example.

Nonblocking coverage limitation: `test_half_year_equal_weight_monthly_mean` supplies identical monthly values, so it cannot distinguish equal-month averaging from many incorrect weighting implementations. The tests also do not exercise full frozen-data/summary reconciliation or the cross-source historical-value differences. Independent recomputation covered the actual dataset and output in this review; expanding regression tests remains a follow-up, not a reported failing test.

## Integration follow-up

After the independent review, the main assistant added the concrete April 2025 and half-year source-vintage disagreements to the README and empirical brief, explicitly retaining uncertainty rather than changing data. The monthly-mean test now uses varying rates, and a frozen-snapshot endpoint/gap regression test was added. The resulting nine-test suite is rerun as part of final integration. This follow-up records main-assistant changes, not a second independent review. Cross-source reconciliation remains unresolved and is a disclosed limitation.
