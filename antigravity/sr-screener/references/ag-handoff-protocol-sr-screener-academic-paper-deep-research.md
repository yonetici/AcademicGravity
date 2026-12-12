## Handoff Protocol: sr-screener → academic-paper / deep-research

- **In:** a protocol from `deep-research` `systematic-review` mode becomes the Protocol
  Architect's source, and its database exports become the input records.
- **Out:** `*_literature_corpus.yaml` follows `shared/contracts/passport/literature_corpus_entry.schema.json`,
  so `academic-paper` (`literature_strategist_agent`) and `deep-research` (`bibliography_agent`)
  treat the screened set as the user's curated corpus through the corpus-first flow in
  `academic-pipeline/references/literature_corpus_consumers.md`. The methods paragraph, PRISMA
  counts and exclusion reasons feed the Methods and Results sections in `academic-paper` `full`
  or `lit-review` mode.
- **Ownership:** screening decisions stay with this skill. The receiving skills read the corpus;
  they do not re-screen it. A disagreement comes back here as an override with a reason.

---

