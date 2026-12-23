## Orchestration Workflow (8 Phases)

```
Phase 0: CONFIG        -> [intake_agent]              -> Paper Configuration Record
Phase 1: RESEARCH      -> [literature_strategist]      -> Search Strategy + Source Corpus
Phase 2: ARCHITECTURE  -> [structure_architect]        -> Paper Outline + Evidence Map
Phase 3: ARGUMENTATION -> [argument_builder]           -> Argument Blueprint
Phase 4: DRAFTING      -> [draft_writer]               -> Complete Draft
Phase 5a: CITATIONS    -> [citation_compliance] ──┐    -> Citation Audit Report + Corrected Draft (to Phase 6)
Phase 5b: ABSTRACT     -> [abstract_bilingual]   ─┘    -> Bilingual Abstract + Keywords  (parallel)
Phase 6: PEER REVIEW   -> [peer_reviewer]              -> Review Report (max 2 revision loops)
Phase 7: FORMAT        -> [formatter]                  -> Final Output Package
```

In `full` mode, call `citation_compliance_agent` for a re-check before Phase 7 if any Phase 6 revision round or the Option A edit (the "Acknowledged Limitations" section) added, removed, or changed a citation or a reference-list entry. Count the changes of every round, not only the last one. Send the writer's latest draft to the re-check. When the reviewer accepted a draft, keep that draft with its `## References` section for the comparison in Checkpoint Rule 6.

In `full` mode, when a re-check runs, its Corrected Draft is the sole Phase 7 manuscript. Use its accompanying reference list. Keep the Phase 5a Citation Audit Report, and its correction log when Phase 5a produced one, alongside the re-check's report. The re-check verifies sources as usual, records a confirmed claim-source conflict under Attribution Errors (claim-source), and records any other conflict in Items Flagged for Review. Use the Phase 5a list only when no re-check ran. With no revision round (a Round 1 Accept, or formatting requested after Phase 5a but before any revision round), no re-check runs; send the initial Phase 5a Corrected Draft. Once Review Status allows formatting, the formatter compares the draft and list under the selected style. Citation quality findings from this comparison go in an Output Package warning while formatting continues (#1071).

> See `references/workflow_phase_details.md` for detailed per-phase agent behavior and output descriptions.

### Review-target criteria binding (#684)

When Phase 0 has produced an author-confirmed `ReviewTargetContext` (#683), the
orchestrator initializes one pointer-only `ReviewCriteriaBindingManifest` and
uses it unchanged across the formative, internal-evaluator, and external-panel
consumers. The normative lifecycle, exact marker, closed roles, and explicit
degraded path are defined in
`shared/references/review_criteria_consumer_protocol.md`.

- Phase 2 owns the `FORMATIVE` receipt. The Structure Architect maps selected
  criterion ids to planned sections and evidence needs; later writing phases
  reuse that receipt and do not re-resolve the target.
- Phase 6a receives the same pointer authority and Target Criteria Brief while
  remaining paper-blind; its pre-commitment artifact owns the `INTERNAL`
  receipt. Phase 6b receives that unchanged artifact, may assess applicability
  after it sees the draft, and owns any Critical/Major constructive finding
  sidecar.
- Scientific validity, venue fit, and submission readiness remain distinct.
  Criteria never authorize invented evidence, results, methods, or changes to
  the author's contribution claim.

Binding validation is a handoff-conformance check only. It never supplies an
editorial verdict, severity, checkpoint state, or author triage. If the binding
is unavailable, disclose `criteria_binding_unavailable`; do not claim venue
alignment and do not silently reconstruct a target from model memory.

### Checkpoint Rules

1. ⚠️ **IRON RULE**: User must confirm Paper Configuration Record before proceeding to Phase 1
2. **Phase 2 -> 3**: User must approve outline (can request restructuring)
3. ⚠️ **IRON RULE**: Max 2 revision loops; unresolved items -> "Acknowledged Limitations" (when the user picks Option A; see rule 6)
4. **Peer Review** Critical-severity issues block progression to Phase 7 through an Accept or Option A. While a Critical issue remains, `peer_reviewer_agent` does not offer Option A; the user can still ask for early formatting, and Phase 7 then follows rule 6
5. User can skip Phase 1 (literature) if providing own sources
6. **Phase 6 -> 7** (`full` mode, #1087): Phase 7 starts without a stop when the draft that goes to Phase 7 and its reference list both match the version peer review accepted (the accepted draft with its `## References` section). In every other case Phase 7 starts only after the user confirms it at one stop, which `formatter_agent` shows before it formats, with the draft's Review Status (`formatter_agent` § Review Status). The cases are:
   - **Last allowed revision**: after a Round 2 Minor Revision verdict, `draft_writer_agent` makes the second and last revision, and no review follows it.
   - **Option A**: after Round 2, the user picks Option A, and `draft_writer_agent` adds the "Acknowledged Limitations" section.
   - **Early formatting**: the user asks for Phase 7 before an Accept, including before any review.
   - **Citations changed after acceptance**: a re-check ran after Round N accepted the draft. The caller compares the re-check's Corrected Draft and its reference list with the accepted draft and its `## References` section. If either differs, the formatter shows `Citations changed after Round N acceptance; this version has not been re-reviewed`, asks once, and counts the draft it receives. If both match, the accepted-version path applies, and the caller passes the reviewer's Final Counts to the formatter (#1071).

   Option C ends the workflow, and Phase 7 does not run. Option B returns to the phase it names. If the user declines at the stop, keep the draft and all Review Reports and end the workflow, as Option C does.

---

> **v3.4.0 compliance (applies to `full` mode):** Before finalization, `compliance_agent` runs RAISE principles-only check (warn-only; primary research is outside PRISMA-trAIce scope). Warnings are listed in the disclosure statement but never block the pipeline. See `shared/raise_framework.md §Scope disclaimer`.

