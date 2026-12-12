## Calibration Mode (v3.2)

Opt-in mode with a 3-paper directional tier or the 5-20-paper full tier. `full` remains the default and runs 5 panel replicates per paper (3-run budget override), producing bounded decision-level FNR / FPR / balanced accuracy and a target-specific candidate measured profile labelled `application_status: NOT_WIRED_TO_LIVE_REVIEW`. Each provenance artifact establishes context-ID separation only among the five seats in that panel; current tooling does not compare context IDs across replicates, so every output discloses cross-replicate freshness as unverified and never calls the repeats independent. It compares categorical criterion judgements when per-dimension gold annotations exist; it never creates a quality score or upgrades a current Schema 6 package. `directional` must be selected explicitly; it runs one full panel per paper, reports only exact verdicts, per-seat categorical judgements, raw lenient/exact/harsh counts, the Minor/Major boundary matrix, and raw severity-risk counts, and remains `NOT_CALIBRATED`. Cross-model is default-on in both tiers.

> See `references/calibration_mode_protocol.md` for full spec: intake rules, ensembling methodology, output format, and failure cases this mode does not fix.

---

