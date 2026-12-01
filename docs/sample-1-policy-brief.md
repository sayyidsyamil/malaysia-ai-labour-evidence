# What Malaysia's unemployment data can and cannot tell us about AI disruption

**AI-assisted working draft for author review. Not submitted.**

Evidence cutoff: 2 December 2026. Data: a frozen OpenDOSM snapshot retrieved on that date. This is descriptive analysis, not an estimate of AI's effect on employment.

## The decision in one minute

Malaysia needs to distinguish a difficult transition into work from a transition made harder by AI. The first can be monitored using public labour statistics. The second requires evidence about actual technology use, tasks and worker outcomes. Treating the two as interchangeable risks funding the wrong response.

The latest common observation in the two downloaded files is **June 2026**, not December. Youth unemployment, ages 15-24, is **10.2%**, compared with **3.0%** overall: a **7.2 percentage-point youth-total gap**. The total includes young people. It is not an adult comparison group.

| Indicator | June 2025 | June 2026 |
| --- | --- | --- |
| Youth unemployment, ages 15-24 | 10.2% | 10.2% |
| Overall unemployment | 3.0% | 3.0% |
| Youth minus overall rate | 7.2 pp | 7.2 pp |

Source: calculations from the frozen DOSM monthly files. Rates are published to one decimal place; pp means percentage points.

This stable June comparison is not evidence that AI has had no effect. Different forces can offset one another in a national total. Nor does a large youth-total gap establish an AI problem: age is not a measure of exposure, adoption or entry-level work.

**Recommended decision:** retain age-specific labour monitoring, but make adoption measurement and credible evaluation part of any AI employment pilot. Do not use the national unemployment rate as a trigger for broad claims about AI displacement.

<!-- pagebreak -->

## 1. Match the evidence before interpreting it

![Unemployment rates, 2016 to June 2026](../outputs/figures/unemployment-rates.png)

Figure 1. Published monthly rates. The shaded interval flags conflicting Census benchmark dates, not an estimated AI event. Source: DOSM; calculations and chart from this repository.

The principal labour-force file contains 201 monthly observations, January 2010 to September 2026. The youth file contains 126, January 2016 to June 2026. Intersecting dates leaves 126 usable matched months. The three-month difference between file endpoints is a coverage difference in this snapshot, not a measured administrative publication delay.

Comparing September's overall rate with June's youth rate would mix reference periods. Forward-filling the youth rate would create an observation that DOSM did not publish. This analysis does neither. A first-of-month date represents the whole reference month, not a daily survey result.

The unemployment rate is the share of labour-force participants who are unemployed, not the share of all people of that age. People outside the labour force do not enter its denominator. Counts are in thousands of persons. The script checks dates, missing months, required fields, finite values, plausible rate bounds, and consistency of overall counts and rates within rounding tolerance.[1,2]

There is a material documentation conflict. Both catalogues place the Census benchmark transition in 2025. The detailed January 2026 monthly report places it in January 2024, in both principal and youth tables.[1-3] The chart separates both boundaries and preserves the raw vintage unchanged. No historical jump is attributed to AI. The focused 2025-2026 comparison starts after either stated transition, although revisions can still affect comparability.

<!-- pagebreak -->

## 2. Check whether the headline survives a fairer window

![Matched January-June unemployment-rate gaps](../outputs/figures/matched-month-gap.png)

Figure 2. Youth-total gaps for identical calendar months. This is not a treatment-control comparison. Source: DOSM; repository calculations.

One month can be misleading. As a sensitivity check, compare January-June in both years rather than a full year with a partial one. The mean of the six published youth rates falls from **10.35% in 2025 to 10.20% in 2026**. The corresponding overall mean falls from **3.08% to 2.95%**. The mean gap is therefore **7.27 versus 7.25 percentage points**. The unrounded difference is about **-0.02 percentage points**, too small to support a confident narrative from rounded published rates.

These are equally weighted monthly means, not pooled six-month unemployment rates. The matched window limits calendar-composition differences; it does not seasonally adjust the data or remove business-cycle changes. No standard errors are supplied by these CSVs, so no statistical-significance claim is made.

Age choice also matters. Using the published 15-30 definition instead gives **6.3% unemployment in June 2026**, a **3.3 percentage-point gap** against the same overall rate. This is a broader, overlapping population, not an independent robustness sample. Report the definition before interpreting the number.

The defensible result is narrow: a large youth-total gap persists in the matched observations, while neither the June comparison nor the six-month summary shows meaningful widening at the published precision. It says nothing by itself about AI-exposed occupations, recent graduates, wage changes or hiring freezes.

**Source-vintage sensitivity is unresolved.** The January 2026 report's youth table gives April 2025 as 10.3%, versus 10.4% in the frozen CSV. Its January-June 2025 youth mean is 10.27%, not the CSV's 10.35%.[3] These are alternative source versions, not interchangeable rows. The very small CSV gap change is not established across vintages; its interpretation must remain provisional.

<!-- pagebreak -->

## 3. What this data cannot show

Neither file measures whether a firm has adopted AI, how intensively staff use it, which tasks changed, or whether a hiring decision was technology-related. A national unemployment stock can remain stable while hiring, exits and labour-force participation change. It can also conceal differences between occupations, industries and locations. Young people are not synonymous with new graduates or junior office workers.

Regressing these aggregate rates on a post-ChatGPT indicator would not solve the missing-measurement problem. The date would bundle technology with recovery, demand, education and other changes. More elaborate models cannot manufacture a counterfactual from an absent adoption variable. This caution is consistent with Mikhail Rosli's KRI Views article distinguishing exposure, adoption and causal attribution, rather than a replication of its other evidence.[4]

## 4. What to measure next

**First, define adoption as behaviour.** Distinguish access to a tool, a first trial, regular use on specific tasks and continued use. Record when each occurred. A licence purchase alone does not establish effective use. These are proposed measurement choices, not indicators already present in this dataset.

**Second, follow workers and firms together.** A bounded voluntary pilot could pair firm size, sector, training and task-level usage with vacancies, hiring, separations, hours, pay and quality. Specify consent, data minimisation and access controls before collection. The feasibility of linkage, representativeness and respondent burden would need separate assessment.

**Third, evaluate support rather than infer causation from a trend.** Where feasible, allocate eligible firms to immediate versus later support, record a baseline and pre-specify benefits, costs and harms. Otherwise justify a comparison design and its assumptions. Track firms that discontinue use. These are proposals, not evidence that an intervention works.

The public-data result supports continued attention to youth transitions into work. It does not justify labelling that challenge AI-caused, or concluding that AI is harmless. A useful next step is a small programme designed to reduce uncertainty, not a large policy claim built on a calendar coincidence.

### Sources and reproducibility

[1] DOSM, Monthly Principal Labour Force Statistics, OpenDOSM catalogue and CSV. [2] DOSM, Monthly Youth Unemployment, catalogue and CSV. [3] DOSM, Labour Force Statistics, January 2026, Tables C and C3. [4] Mikhail Rosli, Why AI Is Not (Yet) Behind Malaysia's Job Losses, KRI Views, 28 September 2026. Exact URLs, metadata discrepancies and checksums: repository docs and data/manifest.json. Reproduce: python src/analyse.py.
