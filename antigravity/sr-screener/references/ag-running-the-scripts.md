## Running the Scripts

Scripts live in this skill's `scripts/` folder (next to this file). Typical sequence:

```bash
S=<this skill's folder>/scripts
python $S/prepare_records.py --inputs exports/ --work sr_work --config screening_config.json
python $S/build_workflow.py ta --work sr_work --protocol screening_protocol.md --config screening_config.json --jobs pilot
#   -> Workflow({scriptPath: "<printed path>"}) after the user approves the cost
python $S/merge_decisions.py --work sr_work --from <run folder or journal.jsonl> --config screening_config.json
python $S/merge_decisions.py --work sr_work --from <runs> --config screening_config.json --pilot-labels pilot_labels.csv
python $S/build_workflow.py ta ... --jobs all        # full run (needs the passing pilot check); later: --jobs pending, --jobs recheck
python $S/build_outputs.py --work sr_work --out Screening_TA --config screening_config.json
```

- `build_workflow.py` embeds the protocol verbatim and the reviewer wording from
  `templates/prompts.md` into a ready-to-run script. Never paste or retype the protocol yourself:
  a paraphrase would give the reviewers different criteria from the ones the user confirmed.
- The Workflow tool runs only when the user has opted into multi-agent orchestration (for
  example by asking for a workflow). Without it, use `--emit-prompts DIR` and one Agent call
  per prompt file, passing that entry's `model` from `index.json` as the call's `model`
  parameter and omitting the parameter only when the entry's `model` is empty (session model).
  Save each returned JSON as `{"label": ..., "decisions": [...]}` in a folder that
  `merge_decisions.py --from` can read. Without any subagents, only `quick` mode
  is honest: a single model reading twice is not two independent reviewers, so say so.
- The run journal is at `<session folder>/subagents/workflows/<runId>/journal.jsonl`; pass
  that folder (or the whole `workflows` folder) to `merge_decisions.py --from`.
- If a run stops (usage limit, closed session), merge what exists, then run
  `build_workflow.py --jobs pending`: only missing decisions and open conflicts are scheduled.
- The first pilot fixes its batch scope in `pilot_batches.json`. Re-piloting cannot widen it
  without a recorded `--pilot-override "<reason>"`. Generated workflows reject runtime job
  replacements and check the IDs they dispatch against the authorized scope.
- `review_state.json` binds every generated result label to this review, dataset, protocol and
  stage's effective screening settings. Reporting labels/flags preserve decisions and pilot validity;
  full-text-only settings do not reset title/abstract screening. Preserve the full label from
  `index.json` when saving manual agent returns. A protocol/screening amendment starts a new revision
  and archives the earlier decisions and QC state in `revision_history.json`; re-pilot and re-screen
  that revision. Results from other reviews/revisions are rejected. Old unbound results need a verified, explicit
  `--legacy-import-reason "<reason>"`, recorded in `decision_audit.json`.
- Pilot comparisons expire when the protocol, title/abstract screening settings, dataset or labels
  change. Full-text preparation waits for every title/abstract decision and QC recheck. If those
  decisions change later, refresh preparation: the retrieved and not-retrieved sets must cover exactly the current
  advances. Missing state files never certify a record as screened; incomplete or stale sets keep
  the counts provisional and withhold methods text.

Setup, fallbacks, cost and resume details: `references/orchestration.md`.

---

