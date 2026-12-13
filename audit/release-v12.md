# AcademicGravity 1.2.0 • Release audit

December 13, 2026 · macOS · Python 3.13 · Antigravity CLI 1.5.30 · source 8eb86695f62632743b369bca8857c5b69bf86ace

> **Addendum (2026-12-13):** docs language normalized to English (2026-12-13). The distribution docs, audit reports, eval guides and tool-facing messages were converted to English; functional multilingual test data (trigger-set.json, eval fixtures, TR skill triggers) and the localized root READMEs were left untouched. Full suite rerun after the change: 172/172 in-tree and 172/172 in the zip round-trip; both ZIPs rebuilt and audit/SHA256SUMS regenerated accordingly.

## Acceptance status

| Check | Result |
|---|---|
| Previous release | 157/157 twice. [Independent rerun and log](repro-v12.md) |
| Current package | 172/172 in the directory and in the unpacked ZIP. The 15 extra checks cover body word counts, line counts and split triggers. |
| Upstream tests | 11,950 passed, 3 skipped, 927 subtests passed. One pytest parameterization warning. Duration 18 min 30 s. |
| [Platform](compatibility-v12.md) | agy plugin validate --strict passed on the extracted plugin. 5 skills, 2 hooks, 0 local agents. Agent cards are role instructions read by the model. |
| Routing | [35-mode matrix](prompt-v12.md). Before curation 24 single, 3 multiple and 31 empty matches. In the final state 50 correct singles and 8 empty distractors. These are substring comparisons. Prompts were observed during development. |
| IPI | 5/5 asset validation. 8 scenarios, 32 prompts per run. No model calls were made. |
| Installer | [Source-tree conflict, selective update, backup and rollback](installer-v12.md) passed. |
| Integrity | The file contents of the five skills are identical in the plugin and standalone-install archives. The reviewer-note sync check passed on all five build copies. |
| Hooks | On synthetic events: announcement JSON, allow for a normal write, deny for a protected skill edit, ask for a command-line write passed. Live event delivery was not measured. |
| Methods | [PRISMA, ROBINS-I, GRADE and meta-analysis](methods-v12.md): 28 files, unchanged on a second application, and source-drift checks passed. |
| Editor and ethics | [COPE, ICMJE, GDPR and KVKK review](ethics-v12.md). The five entries carry consent and data-minimization rules. Application behavior awaits live verification. |

## Entry load

| Skill | First words | Final words | Bytes | Lines |
|---|---:|---:|---:|---:|
| academic-paper | 6430 | 3043 | 22559 | 257 |
| academic-paper-reviewer | 5871 | 2284 | 16813 | 208 |
| academic-pipeline | 7467 | 3013 | 21706 | 271 |
| deep-research | 5560 | 2677 | 19717 | 268 |
| sr-screener | 4787 | 2622 | 18116 | 252 |

The total fell from 30,115 words to 13,639. The five descriptions total 4,342 characters, all YAML headers 6,757 characters. At four characters per token that is roughly 1,086 and 1,689 tokens respectively. These are alternative loading assumptions. References read during the workflow and the model's actual token cost are not included in this measurement.

## First-use acceptance list

- [x] Separate install paths, project directory, uninstall and rollback documented.
- [x] In the Turkish examples, source review, peer review, writing and screening are separated.
- [x] Consent warning added before a confidential document is uploaded.
- [ ] Observe the discovery of only the five top-level skills in a fresh Antigravity session.
- [ ] Run the [live protocol](../tools/evals/RUNBOOK.md) with synthetic content. If consent is missing, verify it stops before document reading and external transfer; log the real tool calls and the selected mode. Evaluate new, previously unseen prompts separately.

## Maintenance

The version source is tools/version.env. When the source is updated, the submodule and SHA change together. Review source diffs, the license and the targets of the method patches. Match the README and CHANGELOG-port entries. Do not hand-edit the generated skills. CI repeats the build and the ZIP tests. A run without the CLI does not count as platform acceptance. Repeat local verification with REQUIRE_AGY=1 before distribution. The ZIP digests belong to this build only.


## Reproducibility

The test round was repeated on files extracted from the same Git tree as source commit c9c66f4 into an empty directory, with the pinned submodule. The compiled skill tree and the plugin ZIP were identical to the first run. Because the standalone install ZIP carries timestamps, its unpacked contents were compared instead.

The IPI examples were regenerated. The manifest SHA-256 of the 32 prompts remained `648badf418ad5d35d83f6eae487f670af4ad348b02692855b88e460076d69d68`. Audit the distribution archives against [SHA256SUMS](SHA256SUMS).

```bash
shasum -a 256 -c audit/SHA256SUMS
```
