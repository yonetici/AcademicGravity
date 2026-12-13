# AcademicGravity 1.2 · Prompt and load audit

The measurements belong to the 1.1.0 base. The body after YAML in the five entry files was counted with Python `len(body.split())`. The description count includes characters after YAML folding; the preamble column counts raw characters between delimiters.

| Skill | Body | To reduce to 5,000 | Description | Preamble |
|---|---:|---:|---:|---:|
| academic-paper | 6430 | 1430 | 795 | 1274 |
| academic-paper-reviewer | 5871 | 871 | 740 | 1203 |
| academic-pipeline | 7467 | 2467 | 667 | 1216 |
| deep-research | 5560 | 560 | 775 | 1230 |
| sr-screener | 4787 | 0 | 825 | 1292 |
| Total | 30115 | 5328 | 3802 | 6215 |

The five descriptions together cost about 951 tokens, the five preambles about 1,554 tokens (4 characters/token assumption). These two scenarios are not added to each other. Real loading and multilingual token counts depend on the client and the model. Do not add the 25 nested upstream copies to the discovery list. The live test expects five names.

First move the file inventories, model selection and examples into references, then only the details belonging to the relevant stage. For the pipeline, the workflow, checkpoints and observer total 1,644 words. Take the remaining load from integration, the file inventory and stage details. Leave a load condition and a path with every move. Authority, text safety, stopping conditions and the routing core stay in the entry.

## Findings

- P1. The full conflict report expected a single-line description. YAML reading and extraction of the negative-scope sentence were added. The earlier short validation could not see this error. Now all five trigger lists are validated.
- P1. The old 40 positive examples covered 25 modes. Ten new examples, an exhaustive registry check for the 35 pairs, rejection of empty or duplicate prompts and CSV comparison were added. An expression in the registry that only hits the wrong target no longer counts as a success.
- P1. In the base version, 219 distinct backticked indexed file references within skills were scanned. There were no missing ones except `.claude/CLAUDE.md`, which is stated as unused during installation. The directory-less `PORT_PATCHES.md` existed only at the distribution root. Do not count short names such as `pipeline_orchestrator_agent.md` and `re_review_mode_protocol.md` as direct run paths.
- P2. When folded YAML lines broke at the hyphen, `fact- check` and `academic- paper` were produced. Disable hyphen folding in the producer. Interpret the old slash commands as natural-language intent. Do not assume they are a command the platform runs.
- P2. The five entries carry Turkish triggers. Comparative examples showing Turkish intent together with the expected first response are insufficient. Test the following pairs in separate sessions during live evaluation.

## Boundary examples

| Prompt | Expected first move |
|---|---|
| Assess whether this source fits my research question. | deep-research / review · ask for the source and the question |
| Evaluate my paper like a review panel. | academic-paper-reviewer / full · ask for the draft |
| Compile the literature as an annotated bibliography. | deep-research / lit-review · clarify the scope |
| Write the literature chapter of my thesis. | academic-paper / lit-review · ask for the section and sources |
| Extract the PRISMA counts from my screening log. | sr-screener / report · ask for the log |
| Do a systematic review and meta-analysis. | deep-research / systematic-review · clarify the protocol |
| Is anything missing in my reviewer response? | academic-paper / rebuttal-audit · ask for the comments and the response, do not produce one |

## Mode and test-id matrix

The score threshold of the first 48 rows is preserved. The last 10 rows are reported additionally. There are 50 positives and 8 distractors in total. This table contains no live success measurement.

| Skill | Mode | Prompts |
|---|---|---|
| academic-paper | abstract-only | TR-AP-02, KO-AP-01 |
| academic-paper | citation-check | TR-AP-04 |
| academic-paper | disclosure | EN-AP-02 |
| academic-paper | format-convert | EN-AP-03 |
| academic-paper | full | TR-AP-01 |
| academic-paper | lit-review | EN-AP-05 |
| academic-paper | outline-only | EN-AP-04 |
| academic-paper | plan | TR-AP-05 |
| academic-paper | rebuttal-audit | TR-AP-03 |
| academic-paper | revision | TR-AP-06 |
| academic-paper | revision-coach | EN-AP-01 |
| academic-paper-reviewer | calibration | EN-APR-03 |
| academic-paper-reviewer | full | EN-APR-01, TR-APR-01, ZH-APR-01, ES-APR-01 |
| academic-paper-reviewer | guided | TR-APR-04 |
| academic-paper-reviewer | methodology-focus | TR-APR-03 |
| academic-paper-reviewer | quick | EN-APR-02 |
| academic-paper-reviewer | re-review | TR-APR-02 |
| academic-pipeline | pipeline | EN-PIPE-01, EN-PIPE-02, EN-PIPE-04, TR-PIPE-01, TR-PIPE-02, TR-PIPE-03, ES-PIPE-01 |
| academic-pipeline | resume_from_passport | EN-PIPE-03 |
| deep-research | fact-check | EN-DR-02 |
| deep-research | full | TR-DR-01 |
| deep-research | lit-review | TR-DR-02, FA-DR-01 |
| deep-research | quick | EN-DR-01 |
| deep-research | review | EN-DR-04 |
| deep-research | socratic | TR-DR-03, ZH-DR-01 |
| deep-research | systematic-review | EN-DR-03 |
| deep-research | three-way-scan | TR-DR-04 |
| sr-screener | adjudicate | EN-SRS-03 |
| sr-screener | audit | TR-SRS-03 |
| sr-screener | ft-screen | EN-SRS-05 |
| sr-screener | pilot | EN-SRS-04 |
| sr-screener | protocol | EN-SRS-02 |
| sr-screener | quick | TR-SRS-04 |
| sr-screener | report | TR-SRS-02 |
| sr-screener | ta-screen | EN-SRS-01, TR-SRS-01, KO-SRS-01, FA-SRS-01 |
