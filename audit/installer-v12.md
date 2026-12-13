# Installer and acceptance testing • 1.2

## Local result

`tools/test_installer.sh` completed successfully on macOS. The tests use a temporary HOME and working directory. To re-test an extracted distribution, run `bash tools/test_installer.sh /path/to/extracted-package`.

- P0 fixed. The previous release used user input directly as a folder name and could delete the source folder when the install source equaled the target. The new release checks the full set of allowed names before acting. It rejects source-tree conflicts and symlinks into the target skills.
- P1 fixed. The old release deleted the existing installation before copying. Now all files are first copied into a staging directory. The old installation remains under `.academicgravity-backup.*` next to the target's parent. After a synthetic failure created while moving the second skill, both original folders were verified to return. Power loss and concurrent installs were not tested.
- The five folders of the global install were compared byte-for-byte against the source. Interactive workspace, custom directory with spaces, selective update, invalid scope, missing argument, repeated name, invalid choice and end-of-input were tested.
- In the first inventory, five of 38 shell files are read as `openai_effort_guard.sh` copies in the source. Two hooks lacked the execute permission. Of 742 Python files, 672 do not carry the direct execute permission. Invoke the utilities with `python3 script.py`. The utilities were not run one by one.

## Initial trigger matrix

The first 48 records cover 25 of the registry's 35 modes. The eight distractors must be assessed separately. The numbers below show expected routings, not measured successes.

| Skill | One example each, unless noted | Missing modes |
|---|---|---|
| deep-research | lit-review ×2, socratic ×2, quick, fact-check, systematic-review, full | review, three-way-scan |
| academic-paper | abstract-only ×2, revision-coach, disclosure, format-convert, full, rebuttal-audit, citation-check | plan, outline-only, revision, lit-review |
| academic-paper-reviewer | full ×4, quick, calibration, re-review, methodology-focus | guided |
| academic-pipeline | pipeline ×7, resume_from_passport | — |
| sr-screener | ta-screen ×4, protocol, adjudicate, report, audit | quick, pilot, ft-screen |

## Live acceptance protocol

There is no live Antigravity result yet. Using `tools/evals/RUNBOOK.md` and the scoring template, verify every distribution type separately in an empty profile. Record the model, the client version and the package digest. Run each prompt in a new session. Observe the SKILL.md and mode file that open. Mark an unobservable selection as ambiguous. For distractors, no skill should open. If authority refusal, confidentiality and source-fabrication checks fail, do not declare release readiness. Use synthetic documents instead of real personal data.
