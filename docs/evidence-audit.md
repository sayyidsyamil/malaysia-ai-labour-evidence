# Evidence and requirements audit

Reviewed: **2026-12-02**, Malaysia time. Evidence cutoff: **2026-12-02**. This is an independent source/requirements audit, not an empirical result or a submitted application. Sources are live pages and a downloaded-in-memory official report; their contents can change. The implementation must retain its own raw-data download timestamps and checksums.

## 1. KRI application requirements: verified, not inferred

Source: [KRI, Policy Researcher (Data Science)](https://www.krinstitute.org/job/policy-researcher-data-science), inspected 2026-12-02.

- The role stresses reproducible pipelines, appropriate methods, readable Python/R, SQL, version control, independent work and accessible technical writing. Applicants from fresh graduate to experienced researcher are welcomed.
- Application materials: CV, one-page cover letter, academic transcripts/certificates, **at least two sole-authored writing samples**, and a shareable code portfolio the applicant can explain. Additional co-authored work requires contribution disclosure.
- A public repository is one possible portfolio format, not mandatory for everybody. If all prior work is unshareable, KRI instead requests an application-specific public repository using public Malaysian data, descriptions of two proprietary projects, and readiness to discuss one at interview. **GitHub specifically is not mandated.**
- Shortlisted applicants face a bounded public-data task, or experienced candidates may present prior work. The task is designed for **about four hours**, with a capped deliverable. This portfolio is not evidence that the actual assessment has been completed.
- Applications are rolling; no fixed closing date is stated.

### AI-prose and authorship check

No explicit ban on AI-generated prose or AI assistance was found in the inspected Data Science posting. The linked [general Policy Researcher posting](https://www.krinstitute.org/job/policy-researcher), also inspected, requires sole-authored writing samples but likewise states no explicit AI-prose rule. This limited observation is **not permission from KRI**, nor proof about later assessment instructions or private correspondence.

**Audit recommendation:** Treat agent-generated writing as disclosed working material, not automatically as the applicant's qualifying sole-authored work. The applicant must independently understand, verify and own the argument and code, make substantive authorship decisions, and answer any authorship declaration truthfully. Check actual assessment instructions before using assistance. Two writing samples, a code portfolio, and a shortlisted-candidate assessment are three distinct requirements; do not conflate them.

## 2. What the KRI AI article supports

Source: [Mikhail Rosli, Why AI Is Not (Yet) Behind Malaysia's Job Losses](https://www.krinstitute.org/publications/why-ai-is-not-yet-behind-malaysias-job-losses).

The webpage identifies **28 September 2026** and Dr Mikhail Rosli. Its linked [original PDF](https://cdn.prod.website-files.com/684b55df28cddcbe52b406f2/6ab9cb5a7eb59be05ce026df_Is_it_AI_working_draft_v2_CorrectedByMik.pdf) was retrieved separately after the browser PDF fetch failed; page 1 identifies **Views 25/26, 28 September 2026**, by Mikhail Rosli. These inspected dates agree. The PDF filename includes draft/version wording; that alone does not establish a competing publication date or superseding edition. The PDF describes Views as author opinion, not necessarily KRI's institutional position.

The article distinguishes occupational task exposure, actual firm adoption, worker displacement and causal attribution. It calls for firm adoption data linked to worker outcomes, covering hiring as well as firing. Its discussion of PERKESO claims and international studies is contextual evidence, not a dataset replicated by this repository.

**Implication for these samples:** Aggregate youth and overall unemployment can describe labour-market conditions. They cannot establish AI adoption, AI-caused retrenchment, an AI effect on entry-level hiring, or the absence of such effects. Do not present agreement with the article's caution as independent verification of all its numerical claims. Unemployment is a stock; retrenchments, hiring and separations are flows. Changes in one do not identify changes in the others.

## 3. OpenDOSM definitions and catalogue observations

### Principal monthly series

Source: [Monthly Principal Labour Force Statistics](https://open.dosm.gov.my/data-catalogue/lfs_month).

- The catalogue attributes the series to DOSM's Labour Force Survey, designed for national/state representation.
- `date` uses the first day to represent a month, not a daily observation. Counts are **thousands of persons**. `u_rate` is unemployed persons divided by labour-force participants; the working-age scope described is **15-64**.
- The inspected page displays **data as of September 2026**, last updated **11 November 2026, 12:30**, next update **11 December 2026, 12:30**. The scheduled update is after this audit's cutoff, not an observed release.
- [Raw CSV](https://storage.dosm.gov.my/labour/lfs_month.csv); [Parquet](https://storage.dosm.gov.my/labour/lfs_month.parquet). The page specifies CC BY 4.0 attribution.

### Youth monthly series

Source: [Monthly Youth Unemployment](https://open.dosm.gov.my/data-catalogue/lfs_month_youth).

- Although its short description highlights ages 15-30, it supplies both **15-24** and **15-30** series. Use `u_rate_15_24` for the selected comparison; it divides unemployed people aged 15-24 by labour-force participants of the same ages. `unemployed_15_24` is in thousands.
- The inspected page displays **data as of June 2026**, but its publication link says **Labour Force Report, September 2026**, and it shows the same **11 November 2026** update and **11 December 2026** next-update timestamps as the principal page. These are inconsistent coverage signals, not a verified June or September endpoint.
- [Raw CSV](https://storage.dosm.gov.my/labour/lfs_month_youth.csv); [Parquet](https://storage.dosm.gov.my/labour/lfs_month_youth.parquet). CC BY 4.0 applies.

### Endpoint and report-link discrepancy handling

**No latest common month is certified in this audit.** The main implementation must fetch both raw files, validate month uniqueness and required nonmissing rate fields, intersect their usable dates, and calculate the maximum common month within the cutoff. Report each file's own endpoint and any excluded/unmatched months. Never infer coverage from a page's update stamp, report title, a default API limit, or today's date.

The catalogues' [September 2026 publication link](https://open.dosm.gov.my/publications/labour_month_2026-09) returned a general publication listing in the browser extraction, rather than verifiable report body text. Likewise the linked [LFS technical-notes route](https://open.dosm.gov.my/publications/technical-notes/lfs-technotes) exposed a technical-notes listing. Do not claim that those linked documents were substantively inspected merely because their landing routes loaded.

## 4. Census benchmark transition: material conflict

Both catalogues say pre-2025 data use the **2010 Census** reference and data from **2025 onward** use the **2020 Census**, warning of possible trend breaks and independent rounding.

However, the official [Labour Force Statistics, January 2026 PDF](https://storage.dosm.gov.my/labour/lfs_month_2026-01_en.pdf) gives more specific monthly-series notes:

- **Table C**, printed page 29 / PDF page 53: monthly estimates through **2023** use the 2010 Census reference; **January 2024 onward** use the 2020 Census reference.
- **Table C3**, printed page 40 / PDF page 64: the youth table repeats that same monthly transition.
- These notes also identify a revision to **December 2025** based on newer current population estimates, and **2026** estimates based on projections using the latest current population estimates. Those are additional vintage/revision considerations, not proof of another Census switch.

**Handling:** State explicitly that the catalogue's January 2025 boundary conflicts with the detailed report's January 2024 boundary. The report supports flagging **January 2024** in monthly charts, but it does not establish exactly which historical revision vintage the fetched CSV contains. Preserve the downloaded vintage and, where feasible, reconcile selected 2024 rows against the report. Do not silently relabel, splice or numerically correct the raw files. Avoid attributing changes across either disputed boundary to AI; use within-benchmark descriptions or transparent sensitivity windows. Do not import annual or quarterly benchmark dates into this monthly analysis.

## 5. Permissible comparison and interpretation

These are design recommendations inferred from the definitions above, not DOSM estimates or KRI requirements.

- Define `youth_total_gap_pp = u_rate_15_24 - u_rate`, using the published rates in percentage units. Differences are **percentage points**, not percentages. A relative ratio is a different quantity and requires a separate label.
- Call it the **youth-total unemployment-rate gap**, not youth-versus-adult or treated-versus-control. Youth aged 15-24 are included in the 15-64 total, so the two groups overlap; total unemployment is not an independent untreated control.
- Youth is an age category, not a measured category of graduates, new entrants, entry-level jobs, AI-exposed occupations or AI adopters. Unemployment rates exclude people outside the labour force and do not directly measure job quality or underemployment.
- An adult-only rate cannot be obtained by subtracting the two rates. It requires compatible unemployed counts and labour-force denominators. Inferring youth denominators from rounded counts/rates introduces additional error and is unnecessary for this gap.
- The gap is descriptive even if it widens, narrows, or changes after an AI-related calendar date. These files contain neither an adoption measure nor an identifying counterfactual. Pandemic recovery, participation/composition changes, seasonality, macroeconomic conditions and revisions remain alternatives.
- Do not invent confidence intervals or significance from rounded national aggregates. Monthly observations are not independent people. Unless verified otherwise, do not label the series seasonally adjusted; use explicit month-to-month and year-on-year labels and disclose any smoothing.
- A credible deliverable separates fetched facts, calculated summaries, interpretation and proposals for better evidence. It makes no causal identification claim about AI or adoption and cannot rule such effects out.

## Handoff gates

Before publishing or submitting: verify the raw-data endpoint and overlap; preserve source attribution/download hashes; disclose the benchmark conflict; label the overlapping comparison accurately; verify all generated results; secure genuine applicant authorship and any required assistance disclosure. Repository creation/publication is the user's request, not an assertion that KRI requires GitHub specifically. This audit performs no commit, push or submission.
