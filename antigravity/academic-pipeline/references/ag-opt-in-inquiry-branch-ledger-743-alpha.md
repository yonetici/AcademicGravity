## Opt-in Inquiry Branch Ledger (#743 alpha)

`ARS_INQUIRY_LEDGER=1` enables the bounded `inquiry-branch-ledger/1.0` memory surface — unset or `0` emits nothing, and even enabled, the second recorded branch is the first lawful publication point. `scripts/inquiry_branch_ledger.py` owns validation, replay, append, and crash recovery; the compact summary renders only at the Stage 1 design-freeze, Stage 2.5/4.5 MANDATORY checkpoints, or after a reopen signal (advisory only — never changes a verdict or checkpoint requirement). Full protocol: `references/opt_in_flags.md`.

---

