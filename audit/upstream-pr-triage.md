# Upstream PR Triage — Port v1.3.0

Record of the port-level triage of the 13 open upstream PRs at base commit
[`8eb8669`](https://github.com/Imbad0202/academic-research-skills) (full SHA
`8eb86695f62632743b369bca8857c5b69bf86ace`, upstream v3.24.5), triaged on 2026-12-13.

> **Note:** We hold no push access to upstream; closing PRs is the maintainer's
> decision — dismissals here are port-level triage records, not upstream actions.

## Integration record

- Base (port v1.2.0 / upstream snapshot): `8eb86695f62632743b369bca8857c5b69bf86ace`
- Integration branch: `integration-1.3.0` (in `release/upstream`)
- New integration SHA: **`fb49022cfb37f25466f05fb0ad4f04c7d52c2481`**
- Merge order: #1160 → #1242 → #1020 → #1004 → #1205 → #1240 → #1241 → #1236, each
  `git merge --no-ff -m "Merge upstream PR #N: <title>"`; on conflict: `git merge --abort`
  and defer; no conflict was hand-resolved.
- Merge commits: #1160 → `6bf45b18`, #1242 → `7319a721`, #1020 → `21132969`,
  #1240 → `8d93ea19`.
- PR test round on the integration branch (only test files present on the branch):
  `test_retraction_status.py`, `test_source_verification_outcomes.py`,
  `test_tier2_sampling_prompt_sync.py`, `test_citation_numbered_style_1239.py`,
  `test_citation_verification_summary.py`, `test_chinese_literature_client.py`
  → **341 passed**. No failing-test reverts were needed.
- Deferred: #1241 only (report-template region overlaps the applied #1240 — needs a combined resolution)
  because those PRs add them; they are not runnable before their PR is merged.

## Triage table

| PR# | Title | Author | Files (lines) | Verdict | Reason |
|---|---|---|---|---|---|
| #1160 | fix(deep-research): a publisher-confirmed work whose DOI resolves elsewhere ends in PLAUSIBLE (#1159) | pinjun99 | 4 (+64/−0) | **APPLIED** | Correctness fix in a shipped skill's verification agent; merges clean, tests green (`test_source_verification_outcomes.py`). |
| #1242 | fix(deep-research): Tier 2 checks every mandatory reference before sampling (#1149) | pinjun99 | 6 (+164/−6) | **APPLIED** | Closes a Tier 2 sampling loophole; reference/protocol docs stay in sync; merges clean, tests green. |
| #1020 | fix(socratic): scope three unscoped rules to goal-oriented mode (#991) | SID-6921 | 3 (+7/−4) | **APPLIED** | Prompt-only mode-scoping fix; removes contradiction with exploratory-mode rules; merges clean. |
| #1004 | fix(scripts): stop draft writer inferring findings from title and method | mvanhorn | 4 (+117/−1) | **APPLIED** (second pass) | `_ci_pytest_manifest.toml` conflict was metadata-only — union-resolved; prompt fix + test verified on the integration branch (422 tests green). |
| #1205 | fix(retraction-status): read a date-only date-time as a day (#1184 items 6 and 7) | chuenchen309 | 3 (+70/−8) | **APPLIED** (second pass) | `CHANGELOG.md` region conflict only — union-resolved; script + test verified on the integration branch. |
| #1240 | fix(citation): don't treat out-of-order numbered [N] lists as IEEE | pinjun99 | 17 (+468/−6) | **APPLIED** | Citation-gate correctness (named-style precedence, style-unconfirmed path); merges clean, `tests/test_citation_numbered_style_1239.py` green. |
| #1241 | fix(citation): count claim-source findings in their own Attribution Errors section, not as format errors | pinjun99 | 15 (+457/−14) | **DEFERRED** (conflict) | 5-file conflict (report template region in `citation_compliance_agent.md`, changelog, CI manifest, dispatch test, evals README) with the applied #1240 — needs a deliberate combined resolution, not an auto-merge. |
| #1236 | Check the DOI registration agency for every DOI in the citation gate (#1232) | pinjun99 | 25 (+1133/−141) | **APPLIED** (second pass) | `CHANGELOG.md` conflict union-resolved; doiRA client, summary schema and fixtures bundled; PR tests verified on the integration branch. Network touchpoint noted for the data-flow review. |
| #1264 | test(scripts): pin the whole guarded wording in two committee-correspondence tests | flipcyde101 | 1 (+14/−4) | **DISMISSED** | Test-only (we ship no tests). |
| #1262 | test(scripts): serialize the tests that edit tracked files in place (#1248) | Imbad0202 | 7 (+301/−0) | **DISMISSED** | Test-only (we ship no tests). |
| #1225 | docs(setup): add openSUSE install command for Pandoc | Avinesh Kumar | 2 (+6/−0) | **DISMISSED** | SETUP docs are out of the port's runtime scope (the port ships no `docs/SETUP.md`). |
| #1096 | fix(academic-paper): other citation styles check structure only (#1093) | Imbad0202 | 2 (+69/−30) | **DISMISSED** | On hold upstream; conflicts with the applied citation set (#1240 touches the same detection/report region). |
| #1081 | docs(antigravity): run evidence for the Antigravity wrapper (#879) | MohammadSlo | 12 (+1142/−0) | **DISMISSED** | Draft Antigravity-wrapper docs/run evidence superseded by this port (the port *is* the Antigravity distribution). |

## Verdict key

- **APPLIED** — merged onto the integration branch (`--no-ff`), PR tests pass.
- **DEFERRED (conflict)** — merge aborted per protocol; recorded for a later release.
- **DEFERRED (failing tests)** — none this round (no reverts performed).
- **DISMISSED** — not applied; port-level triage decision (test-only / out of scope /
  superseded / conflicts with the applied set).
