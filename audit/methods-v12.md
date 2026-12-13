# AcademicGravity 1.2 — Methodology referee

The scope is the 1.1.0 package's deep-research agents, the systematic-review guide, the report and protocol templates. Lines refer to the initial copy. For the findings, reproducible correction tools live in tools/method_patches.py and tools/test_method_patches.py.

| Priority | Location | Findings and acceptance criteria |
|---|---|---|
| P1 M6 | references/systematic_review_toolkit.md item 7 and templates/prisma_report_template.md 100,398 | A single database does not suffice for the final report. For example, if two databases and one registry were searched, give the queries, limits and filters actually run for all three. Keep the sample draft query in the protocol. If a registry is absent, explain and justify the changes. |
| P1 M7 | agents/risk_of_bias_agent.md 124–128,203 | Observational design alone must not select ROBINS-I. For non-randomized results targeting intervention effects, specify the 2016 version and the target trial. For exposure, diagnosis or prevalence, additionally choose the appropriate tool. Drop a critical-risk outcome from the syntheses and keep the rationale in the record. Do not claim completion without the full tool. |
| P1 M8 | agents/meta_analysis_agent.md 231,300 and guide section 6 | In the ROBINS-I approach start high and rate down; in the classic observational approach start low. Do not penalize confounding twice. Justify precision also for important results that were not pooled. |
| P1 M8 | Same agent 56,135,191,263,283–302 | Mechanical decisions for I². Justify the model by the estimand. State the uncertainty in small samples. Preserve the absolute-risk information of studies with zero events in both arms. Do not derive effect sizes from p and total n alone. |
| P1 M8 | Same agent 190–194 and the report template 186 | Examine missing evidence in every synthesis. Ten studies do not by themselves suffice for an asymmetry test. Examine the precision change and the criterion. Do not use the original Egger test for OR and SMD. Asymmetry alone does not prove publication bias. |

## Check

After the build, run `python3 tools/test_method_patches.py antigravity` at the project root. On a temporary copy it tests the reproducibility of the patches, the equality of outputs with the published files, and the rejection of unexpected source changes. This audit does not verify the model's live behavior, full PRISMA compliance, or the output of statistical software. In the live test, in the synthetic example where 14 publications correspond to 13 independent studies, record, report and study counts must be kept separate, and the same study must not be weighted twice.

## Primary sources

- [PRISMA 2020 checklist](https://www.prisma-statement.org/prisma-2020-checklist) and [item 7 explanation](https://www.bmj.com/content/372/bmj.n160)
- [Cochrane 25, ROBINS-I and critical risk](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-25)
- [Cochrane 14, GRADE starting levels](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14)
- [Cochrane 10, synthesis and heterogeneity](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)
- [Cochrane 13, missing evidence and asymmetry](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-13)
