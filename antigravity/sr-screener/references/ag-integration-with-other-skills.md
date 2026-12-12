## Integration with Other Skills

```
deep-research (systematic-review: question, protocol, search)
  -> sr-screener (protocol -> pilot -> ta-screen -> ft-screen -> report)
    -> academic-paper (full / lit-review: Methods, Results, PRISMA flow)
```

- `deep-research` `systematic-review` mode keeps the question, the search, risk of bias and the
  synthesis; this skill takes over only the study selection in between.
- `academic-pipeline` does not dispatch this skill as a stage. Run it on its own and bring its
  corpus file into the pipeline through the Material Passport `literature_corpus[]` port.

---

