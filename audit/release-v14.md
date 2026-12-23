# AcademicGravity 1.4.0 • Release audit

December 23, 2026 · macOS · Python 3.13 · Antigravity CLI (`agy plugin validate --strict`) · source `ecde10b9faa1a2be0816964f881ffef15e337291` (upstream **v3.24.7** tag `1b5183b9` + 2 remaining PRs: #1020, #1004)

## Scope of 1.4.0

- Rebased onto official upstream **v3.24.7** (`1b5183b9`), absorbing `v3.24.6` and `v3.24.7` (PyYAML 6.0.5, citation-check fixes, import repairs, opt-in DOI retraction checks, and upstream merges of #1160, #1242, #1205, #1240, #1241, #1236, #1275, #1281).
- Reduced fork divergence on `integration-1.4.0` to **2** unmerged upstream PRs: #1020 (socratic-mentor goal-oriented scoping) and #1004 (draft-writer no-inference rule, 4/4 pytest passed).
- Moved `## Anti-Patterns` to `references/ag-anti-patterns.md` in `tools/compact.py` so all 5 skills remain comfortably under the 24,000-byte / 5,000-word entry budget.
- Added automated weekly upstream-drift CI (`.github/workflows/upstream-drift.yml`), issue templates (`.github/ISSUE_TEMPLATE/`), README "vs Upstream" comparison tables, and a 45-minute live verification protocol ([tools/evals/LIVE-QUICKCHECK.md](../tools/evals/LIVE-QUICKCHECK.md)).

## Acceptance status

| Check | Result |
|---|---|
| Package validation (in-tree) | **172/172** passed, 0 failed (`tools/validate_package.py`). |
| Package validation (unpacked ZIP) | **172/172** passed, 0 failed (round-trip verification). |
| Platform CLI validation | `agy plugin validate --strict` passed (`skills 5 · agents 0 · rules 0 · hooks 2 · mcpServers 0 · sidecars 0 · themes 0`). |
| Description length lint | All 5 skills under 1024 code points (`deep-research` 881, `academic-paper` 938, `academic-paper-reviewer` 845, `academic-pipeline` 735, `sr-screener` 943). |
| Static routing (evals) | 58 prompts across 35 modes: **50** single-skill matches, **0** ambiguous, **0** wrong skill, **8** distractors with **0** false fires. |
| Hooks (synthetic events) | Session announcement JSON + 3 write-guard events (`allow`, `deny`, `ask`) passed. |
| Methodology patches | **28** published copies passed idempotency and drift-rejection checks. |
| Installer round-trip | Global, workspace, selective update, backup/rollback, and spaced custom-path checks passed. |
| IPI & sync probes | 5/5 skills passed `run_indirect_prompt_injection_probe.py validate-assets` and `check_review_form_note_sync.py`. |
| Archive integrity | Identical 5-skill trees between plugin and standalone ZIPs; SHA-256 digests recorded in [SHA256SUMS](SHA256SUMS). |

## Distribution checksums

Verify both v1.4.0 release archives against [SHA256SUMS](SHA256SUMS):

```bash
shasum -a 256 -c audit/SHA256SUMS
```

## Next verification milestone (Live)

Run [tools/evals/LIVE-QUICKCHECK.md](../tools/evals/LIVE-QUICKCHECK.md) (~45 min) in a fresh Google Antigravity session and record observed routing precision/recall and hook behavior in `audit/live-v14.md`.
