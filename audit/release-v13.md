# AcademicGravity 1.3.0 • Release audit

December 23, 2026 · macOS · Python 3.13 · Antigravity CLI (`agy plugin validate --strict`) · source `fb49022cfb37f25466f05fb0ad4f04c7d52c2481` (upstream v3.24.5 base `8eb86695` + 7 integrated upstream PRs)

## Scope of 1.3.0

Built on top of the [v1.2.0 acceptance baseline](release-v12.md). Integrated 7 targeted upstream PRs (#1160, #1242, #1020, #1004, #1205, #1240, #1236) onto `8eb86695` via `integration-1.3.0` (`fb49022c`); full 13-PR triage record in [upstream-pr-triage.md](upstream-pr-triage.md).

## Acceptance status

| Check | Result |
|---|---|
| Package validation (in-tree) | **172/172** passed, 0 failed (`tools/validate_package.py`). |
| Package validation (unpacked ZIP) | **172/172** passed, 0 failed (round-trip verification). |
| Platform CLI validation | `agy plugin validate --strict` passed (`skills 5 · agents 0 · rules 0 · hooks 2 · mcpServers 0 · sidecars 0 · themes 0`). |
| Description length lint | All 5 skills under 1024 code points (`deep-research` 881, `academic-paper` 938, `academic-paper-reviewer` 845, `academic-pipeline` 735, `sr-screener` 943). |
| Static routing (evals) | 58 prompts across 35 modes: **50** single-skill matches, **0** ambiguous, **0** wrong skill, **8** distractors with **0** false fires (`tools/evals/routing_conflicts.py`). |
| Hooks (synthetic events) | Session announcement JSON + 3 write-guard events (`allow` normal write, `deny` protected skill edit, `ask` command-line write) passed (`tools/check_release.py`). |
| Methodology patches | **28** published copies passed idempotency and drift-rejection checks (`tools/test_method_patches.py`). |
| Installer round-trip | Global, workspace, selective update, backup/rollback, and spaced custom-path checks passed (`tools/test_installer.sh`). |
| IPI & sync probes | 5/5 skills passed `run_indirect_prompt_injection_probe.py validate-assets` (8 scenarios, 32 prompts/replicate) and `check_review_form_note_sync.py`. |
| Archive integrity | Identical 5-skill trees between plugin and standalone ZIPs; SHA-256 digests recorded in [SHA256SUMS](SHA256SUMS). |
| Upstream PR test round | 341 passed (initial pass) and 422 green after second-pass merges on `integration-1.3.0` (details in [upstream-pr-triage.md](upstream-pr-triage.md)). |

## Distribution checksums

Verify both v1.3.0 release archives against [SHA256SUMS](SHA256SUMS):

```bash
shasum -a 256 -c audit/SHA256SUMS
```

## Remaining live-session checks

Live model accuracy and real-session hook delivery remain unmeasured; run [tools/evals/RUNBOOK.md](../tools/evals/RUNBOOK.md) with synthetic content before relying on live behavior.
