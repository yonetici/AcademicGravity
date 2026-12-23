# CHANGELOG (Port) — Academic Research Skills · Antigravity Edition

Format: Keep-a-Changelog; port versions follow [SemVer]. Upstream mapping in every entry.
Source: https://github.com/Imbad0202/academic-research-skills (CC-BY-NC-4.0, © Cheng-I Wu)

## [1.4.0] — 2026-12-23 · upstream v3.24.7 (`1b5183b9`) + 2 remaining PRs (integration branch `integration-1.4.0` @ `ecde10b9faa1`)

- Rebased port onto official upstream **v3.24.7** (`1b5183b9`), absorbing 66+ upstream commits including `v3.24.6` and `v3.24.7` (PyYAML 6.0.5 compatibility, citation-check fixes, import repairs, opt-in DOI retraction checks, and upstream merges of #1160, #1242, #1205, #1240, #1241, #1236, #1275, #1281).
- Reduced fork divergence to only **2** unmerged upstream PRs: #1020 (socratic-mentor goal-oriented mode scoping) and #1004 (draft-writer no-inference rule, with union-resolved `_ci_pytest_manifest.toml`).
- Added automated weekly upstream-drift detection workflow (`.github/workflows/upstream-drift.yml`), GitHub issue templates, and an "AcademicGravity vs Upstream" comparison table in the localized READMEs.

## [1.3.0] — 2026-12-13 · upstream 8eb8669 + integrated PRs (integration branch `integration-1.3.0` @ `fb49022cfb37`)

Integrated 4 of the 8 targeted upstream PRs (triage record: `audit/upstream-pr-triage.md`):

- #1160 — a publisher-confirmed work whose DOI resolves elsewhere now ends in PLAUSIBLE (source-verification agent keeps both records and the Tier 0 `DOI_MISMATCH` flag).
- #1242 — Tier 2 checks every mandatory reference (Tier 0 referrals, tier_3/tier_4, flagged) before random sampling; coverage counts distinct checked references.
- #1020 — three socratic-mentor rules scoped to goal-oriented mode; exploratory mode gets its own non-prohibited stagnation message.
- #1240 — a numbered `[N]` reference list that is not in first-appearance order is no longer auto-detected as IEEE; the agent asks which style to check and runs only style-independent checks meanwhile.

Applied in a second pass with union-resolved upstream metadata files: #1004, #1205, #1236. Deferred: #1241 only (report-template region overlaps the applied #1240). Dismissed (port-level triage): #1264, #1262 (test-only), #1225 (SETUP docs), #1096, #1081.

## [1.2.0] — 2026-12-13 · upstream 8eb8669

- Added 24,000-byte and 5,000-word limits to the five entry files. Details in the respective skill's references directory.
- Added consent checks for confidential peer review and external sharing. PRISMA, ROBINS-I, GRADE and meta-analysis guidance updated.
- Added backup and rollback during installation, comparison for the two ZIPs, trigger examples for the 35 modes and CLI validation.

## [1.1.0] — 2026-12-11 — patched variant (upstream @8eb8669, v3.24.5 +36 commits)

### Added
- Antigravity lifecycle hooks add-on (`hooks/`): PreToolUse write-scope guard (fail-open) + SessionStart announcement; `INSTALL-HOOKS.md` setup guide.
- Plugin/Marketplace wrapper builder (`tools/build_plugin.py` → `plugin.json` + `skills/` + logo + hooks).
- Turkish triggers (5 skills; previously 0) and negative triggers ("Don't use for …") — for routing disambiguation.
- User documentation: `QUICKSTART.md`, `EXAMPLES-PROMPTS.md` (TR+EN), README FAQ.
- `tools/evals/`: 48-prompt trigger set (16 EN + 16 TR + 8 multilingual + 8 distractors), routing conflict analyzer, 3 canonical-task rubrics, golden-answer fixtures, live-run RUNBOOK.
- IPI (indirect prompt injection) evaluation fixtures now ship in the package — the probe runs in the receiving environment.

### Changed
- **Token savings (progressive disclosure):** mode protocol sections moved under `references/` (before/after word counts in `manifest.json`); MODE_REGISTRY pointer stays in the body.
- **Descriptions** rewritten: shortened (~25% lower preload), trigger ownership clarified.
- `metadata.related_skills` list → string; `metadata` values fully string (Agent Skills standard).
- `docs/` packaging made file-based: only referenced documents (instead of 108 design files × 5 copies); dist 74→~50 MB, zip ~24→~17 MB.
- Version constants moved to a single source (`tools/version.env`); manifest versions verified against it.

### Fixed
- ROBINS-I overall judgement rule (official Table 3 thresholds) — `M1-robins-i-overall`.
- Fixed-effect prescription in few-study meta-analyses → REML + Hartung-Knapp — `M2-few-studies-model`.
- Unconditional 0.5 continuity correction in zero-event cells → correction-free methods + sensitivity analysis — `M3-zero-cell-correction`.
- GRADE rate-up restriction (observational evidence only) — `M5-grade-rate-up-scope`.
- Broken `../shared/` paths (2); port notice for `/ars-*` and nested folders — `P4-*`.
- INSTALL.md: ruamel-yaml dependency + verification command; `--workspace` pwd warning; zip extraction example.

### Security
- Write-scope guard ported to the Antigravity hook format (optional add-on).

## [1.0.0] — 2026-12-11 — first port (upstream v3.24.5, commit 8eb8669)

- Self-contained 5-skill Antigravity distribution; transitive-closure packaging; 115-check validation suite; installer script; TR+EN documentation.
