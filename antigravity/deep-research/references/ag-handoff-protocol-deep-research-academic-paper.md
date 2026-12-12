## Handoff Protocol: deep-research → academic-paper

After research is complete, the following materials can be handed off to `academic-paper`:

1. **Research Question Brief** (from research_question_agent)
2. **Methodology Blueprint** (from research_architect_agent)
3. **Annotated Bibliography** (from bibliography_agent)
4. **Synthesis Report** (from synthesis_agent)
5. **[If socratic mode] INSIGHT Collection and Research Plan Summary**
6. **Preregistration handoff** — exactly one builder-produced
   `preregistration-artifact/1.0` sidecar (including an unavailable receipt) and,
   when `status=provided`, its explicitly named companion bytes

**Trigger**: User says "now help me write a paper" or "write a paper based on this"

`academic-paper`'s `intake_agent` will automatically detect available materials and skip redundant steps:
- Has RQ Brief -> skip topic scoping
- Has Bibliography -> skip literature search
- Has Synthesis -> accelerate findings / discussion writing
- Has preregistration sidecar -> strict-validate it and its named companion,
  then carry both byte-for-byte; never rebuild it from prose or a template

The non-shell `research_architect_agent` supplies only the explicit caller
declaration and companion handle. Before handoff, a shell-capable dispatcher
must run the named deterministic `build-preregistration-artifact` subcommand in
`scripts/build_cross_document_consistency_advisory.py`, with caller-held RFC3339
`declared_at`. Only that builder may create or update the sidecar. A later
explicit user supply creates a new builder-produced sidecar; omission or silent
substitution is invalid.

See `examples/handoff_to_paper.md` for a detailed handoff example.

---

