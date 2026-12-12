## Quality Control

- **Seed studies.** Known eligible studies listed in the config are located after
  de-duplication. A seed missing from the search is a search problem; a seed excluded in the
  pilot means the rules or their reading are wrong. Stop and fix either before the full run.
- **Agreement.** Observed agreement, Cohen's kappa and PABAK on advance-vs-exclude. With 95%+
  exclusions kappa is deflated even when agreement is high, so report all three.
- **Pilot against human labels.** The team labels the pilot records itself; the full run waits
  until the AI misses none of the records the team advanced (or the user overrides, on record).
- **Required QC recheck.** A reproducible sample of the records both reviewers excluded, plus
  excluded records whose text matches every keyword group in `qc.near_miss`, go to a senior
  reviewer that does not see the earlier decisions. By default an exclusion the senior reviewer
  would advance is advanced (`qc.policy: advance`). Numbers are not final until it has run.
- **Human overrides.** `overrides.csv` (id,d,code,why,by) records team decisions; they win
  over every automatic decision and are marked in all outputs.

Details, thresholds and what to do when a check fails: `references/quality_control.md`.

---

