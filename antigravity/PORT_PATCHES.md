# Port Patches — Academic Research Skills (Antigravity Edition)

*PORT_PATCHES.md — every point where the patched variant deliberately deviates from upstream.*
*Machine-readable counterpart: `manifest.patches.json` (the validator verifies parity through it).*

Upstream reference: v3.24.7, tag `1b5183b9` + integration branch `integration-1.4.0` @ `ecde10b9faa1` (only #1020 and #1004 remain outside upstream main) · Port: **v1.4.0 (patched)** · License: CC-BY-NC-4.0 (© Cheng-I Wu)

## A. Methodology corrections (literature-backed; team methodology-reviewer findings M1–M3, M5)

| ID | File (applied to every packaged copy) | Change | Rationale |
|---|---|---|---|
| `M1-robins-i-overall` | `deep-research/agents/risk_of_bias_agent.md` | "Overall judgement = worst domain" rule → official ROBINS-I Table 3 threshold rules (Low/Moderate/Serious/Critical) + NI domains no longer automatically join the maximum | Sterne 2016, BMJ i4919; the mechanical rule makes every study with an NI domain automatically NI |
| `M2-few-studies-model` | `deep-research/agents/meta_analysis_agent.md` | "Use fixed-effect with <5 studies" → REML/Paule-Mandel + Hartung-Knapp (or Kenward-Roger) CIs; final model choice with M8 tied to the estimand and assumptions | IntHout 2014; Cochrane Handbook 10.10.4; FE artificially narrows CIs with few studies |
| `M3-zero-cell-correction` | `deep-research/agents/meta_analysis_agent.md` | "Add the 0.5 continuity correction" → prefer correction-free MH/Peto/GLMM; if mandatory, treatment-arm (Sweeting 2004) + sensitivity analysis | BMJ EBM 2018;21:72; Tsujimoto 2024: a fixed 0.5 bends ORs toward the null |
| `M5-grade-rate-up-scope` | `deep-research/agents/meta_analysis_agent.md` | Added "(observational evidence only)" restriction to the GRADE rate-up items | GRADE rule: RCT evidence starts at HIGH and is only rated down |

## B. Path and surface corrections (team prompt-auditor finding P-4)

| ID | Scope | Change |
|---|---|---|
| `P4-broken-shared-paths` | All SKILL.md bodies | `../shared/…` → `shared/…` (in-package resolution; 2 broken links) |
| `P4-inactive-surfaces` | All SKILL.md (port notice) | `/ars-*` slash commands, `AskUserQuestion`, model pins are inactive in Antigravity — mode names are used instead |
| `P4-ghost-note` | All SKILL.md (port notice) | Nested `<skill>/` folders are upstream reference copies; only the top-level 5 folders are skills |

## C. Frontmatter refresh (team findings P-6 + 7-F2 + UX)

| Item | Change |
|---|---|
| `description` | Rewritten in all 5 skills: shorter (preload savings), distinctive triggers, **Turkish triggers added** (previously 0), **negative triggers** ("Don't use for …") added |
| `metadata.related_skills` | List → single string (Agent Skills standard: metadata values must be strings) |
| `metadata.port_variant` | `patched` added (faithful/patched split traceable from the manifest) |

## D. Mode protocol relocations (progressive disclosure — token savings)

Applied by `tools/extract_modes.py`; for each move: the section text is moved **byte-for-byte** into a new/existing file under `references/`, a short pointer stays in the body, and the paired sync-lint scripts are put into port-mode. The current list lives in `manifest.patches.json` → the `patches` field.

Relocation list (audit/2-prompt-auditor.md §1.3; body word counts before → after):

| Patch | Skill | Relocated section | Target file | Words |
|---|---|---|---|---|
| `PD1` | academic-paper | § v3.6.6 Generator-Evaluator Contract Protocol (1,719) | `references/generator_evaluator_contract_overview.md` (new) | 9,506 → 6,441 |
| `PD2` | academic-paper | § Revision Mode Patch Protocol (#390) mechanism copy (345; the #1068/#936 paragraphs stay in the body) | `references/revision_patch_protocol.md` (existing, appended) | ↑ |
| `PD3` | academic-paper + deep-research | review-form-note (#921) body copies (978 ×2) | `shared/references/review_form_note.md` (canonical; copy removed) | ↑ |
| `PD4` | academic-paper | Output/dispatch details around Operational Modes: disclosure contract + acronym check #849 (74), committee routing (125), Citation-Check output (262), Rebuttal-Audit "What it produces" (54) | `references/mode_selection_guide.md` (existing, appended) | ↑ |
| `PD5` | academic-paper-reviewer | 4 decision-letter attachment protocols + author letter (#849/#1001/#1002/#1108/#1078; 1,930) | `references/decision_letter_attachments.md` (new) | 8,111 → 5,876 |
| `PD6` | academic-paper-reviewer | #684 criteria binding (213), Cross-Model Reviewer Track (243), Sprint Contract Hard Gate (208) — replaced with pointers | `shared/references/review_criteria_consumer_protocol.md` + `shared/cross_model_verification.md` + `references/sprint_contract_protocol.md` (existing) | ↑ |
| `PD7` | academic-pipeline | opt-in flag paragraphs (213), Inquiry Ledger #743 (183), #660/#672 consultation detail (183+173), Cross-run Adjudication #673 (232) | `references/opt_in_flags.md` (new) | 8,127 → 7,467 |
| `PD8` | deep-research | #916 per-source method-weaknesses block (327) | `references/per_source_method_weaknesses.md` (new; in-package canonical copy) | 6,766 → 5,560 |
| `PD9` | 5 skills | `scripts/check_review_form_note_sync.py` put into PORT-MODE: if the body block is absent, the canonical file is verified against RF-1/RF-3 → PASS ("PORT-MODE: body block relocated; canonical file verified") | — | — |

Scripts put into port-mode: `check_review_form_note_sync.py` (5 copies). Because `check_method_weaknesses_sync.py` is NOT in the package (upstream `scripts/` + `shared/references/per_source_method_weaknesses.md` were not embedded in the package), there is no script to port; the PD8 block was moved into the in-package canonical file. Known trace: `check_pipeline_boundary_semantics.py` full-file sha locks denote nested mirror copies in the package layout, so a top-level SKILL.md change does not burn it; `check_tortured_phrase_screening_integration.py` keeps the #660 markers in the pointer summary (PASS).

## E. Verification

- `tools/validate_package.py`: patched files are verified against the md5 recorded in `manifest.patches.json` (drift guard); every other file is expected to be byte-identical to upstream.
- The faithful (byte-parity) variant can be regenerated from upstream content via `git` if needed.

## AG12 and M6–M8

The execution and confidentiality rules in the entry files take precedence over older assumptions. M8 updates the M2 model-selection recommendation. Details are recorded in manifest.patches.json.

## F. Upstream PR integrations (port v1.3.0)

Selected upstream PRs merged onto base `8eb8669` via branch `integration-1.3.0` (merge commits in `upstream/`); full triage of all 13 open PRs in `audit/upstream-pr-triage.md`. These are upstream content integrations, not port-authored patches: the validator keeps verifying them against the recorded upstream md5 via the normal byte-parity path.

### F.1 Applied

| PR | Title | File sets | Why it fits the port |
|---|---|---|---|
| #1160 | fix(deep-research): a publisher-confirmed work whose DOI resolves elsewhere ends in PLAUSIBLE (#1159) | `deep-research/agents/source_verification_agent.md`; `scripts/_ci_pytest_manifest.toml`; `scripts/test_source_verification_outcomes.py` (new, port-ships); `CHANGELOG.md` | Closes a source-verification correctness gap in the deep-research skill the port ships; new sync test ships with the package as an upstream file. |
| #1242 | fix(deep-research): Tier 2 checks every mandatory reference before sampling (#1149) | `deep-research/agents/source_verification_agent.md`; `deep-research/references/cross_agent_quality_definitions.md`; `deep-research/references/semantic_scholar_api_protocol.md`; `scripts/_ci_pytest_manifest.toml`; `scripts/test_tier2_sampling_prompt_sync.py` (new, port-ships); `CHANGELOG.md` | Fixes a sampling loophole (mandatory Tier 0 referrals could be skipped by the 50% sample); reference + protocol docs stay in closure sync. |
| #1020 | fix(socratic): scope three unscoped rules to goal-oriented mode (#991) | `deep-research/agents/socratic_mentor_agent.md`; `evals/heldout/within_session_ideation_diversity/nonproduction_variant.json`; `CHANGELOG.md` | Removes mode-contradiction in the socratic mentor prompt (exploratory mode no longer auto-advances/auto-ends against its own rules). |
| #1240 | fix(citation): don't treat out-of-order numbered [N] lists as IEEE | `academic-paper/SKILL.md`; `academic-paper/agents/citation_compliance_agent.md`; `academic-paper/references/citation_format_switcher.md`; `academic-paper/references/mode_selection_guide.md`; `plugin-evals-citation-check/09-numeric-authorsorted-unnamed/` (8 files); `plugin-evals-citation-check/README.md`; `scripts/_ci_pytest_manifest.toml`; `scripts/test_check_command_skill_dispatch.py`; `tests/test_citation_numbered_style_1239.py` (new, port-ships); `CHANGELOG.md` | Stops the citation gate from auditing author-sorted numbered styles against IEEE rules; numbered-style-unconfirmed path asks the user instead. |

Merge commits: #1160 → `6bf45b18`, #1242 → `7319a721`, #1020 → `21132969`, #1240 → `8d93ea19`, #1004 → `761b4dd6`, #1205 → `dc07da8b`, #1236 → `fb49022c` (each `--no-ff`; #1004/#1205/#1236 union-resolved on upstream metadata files).

### F.2 Deferred (merge conflicts against the applied set — recorded, not applied)

| PR | Title | Blocking conflicts | Notes |
|---|---|---|---|


| #1241 | fix(citation): count claim-source findings in their own Attribution Errors section, not as format errors | `CHANGELOG.md`; `academic-paper/agents/citation_compliance_agent.md`; `plugin-evals-citation-check/README.md`; `scripts/_ci_pytest_manifest.toml`; `scripts/test_check_command_skill_dispatch.py` | Same report-template region as the applied #1240; needs a deliberate combined resolution, not an auto-merge. |


### F.3 Dismissed (port-level triage; see audit/upstream-pr-triage.md for reasons)

#1264, #1262 — test-only (the port ships no test suite). #1225 — SETUP docs out of runtime scope. #1096 — on-hold upstream and conflicts with the applied citation set (#1240). #1081 — draft Antigravity wrapper docs superseded by this port.
