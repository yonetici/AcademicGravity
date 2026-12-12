## Model Tiering

Reviewer models are set per role in `screening_config.json` (`models`), and the exact model
names for the methods text in `model_labels`. The cost check shows them before every fan-out.

| Profile | Reviewers A/B | Adjudicator / QC | Full text | When |
|---------|---------------|------------------|-----------|------|
| standard (default) | sonnet | sonnet | sonnet | most reviews |
| quality | sonnet | opus | opus | small searches, high-stakes reviews |

For the `quality` profile, put these explicit per-role models in `screening_config.json`:

```json
{"models": {"A": "sonnet", "B": "sonnet", "ADJ": "opus", "QC": "opus", "FTA": "opus", "FTB": "opus", "FTADJ": "opus"}}
```

Both named profiles pin every screening role; neither inherits the session model.

The costly screening error is a wrong exclusion, and it is rarely caught later, so the shipped
defaults use Sonnet for every screening role and no profile offers a smaller model. A per-role
override in `models` remains possible; the cost check prints any role that differs from the
default, so the user confirms the model that will run.

`ARS_MODEL_TIERING` (`shared/model_tiering.md`) does not change these per-role choices: this
skill's four agents are listed in the suite's classification table, but the screening calls take
their model from the config, which the user confirms at the cost check. The main-session agents
(Protocol Architect, QC Auditor, Reporter) run on the session model.

---

