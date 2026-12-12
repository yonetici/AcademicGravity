## Revision Mode Patch Protocol (#390)

In revision mode, `draft_writer_agent` does NOT re-emit the complete paper. The round runs **anchorize → patch → deterministic apply → finalizer**, confining the regeneration surface to the blocks the revision explicitly touches (DELEGATE-52 blast-radius containment). The full protocol — artifact and naming conventions, authority binding, patch schema, Mode B command sequence, apply/replay semantics, and the revision-evidence bundle — is `references/revision_patch_protocol.md`; read it before running a revision round. Orchestrated runs follow `pipeline_orchestrator_agent.md` § Revision-Round Patch Sequencing.

**Citation check after revision (#1068).** In standalone revision mode (agents 8->5->6), `citation_compliance_agent` runs after the patch is applied. It does not edit the applied draft, its reference list included, and emits no Corrected Draft. It returns the Citation Audit Report with each fix as a proposal (location, current text, exact replacement) and the Corrected Reference List as a proposal. To change the draft, the author carries these fixes into a later revision round; an edit made outside a patch round is not covered by the revision evidence bundle. Pipeline revision rounds follow the orchestrator's Revision-Round Patch Sequencing, which does not dispatch this agent; there the Stage 2.5 and 4.5 integrity gates check citations.

**Abstract after revision (#936).** Revision mode does not re-run `abstract_bilingual_agent`, so an abstract changes only where an author-approved target covers its blocks. A standalone revision's delivery always says the abstract was not regenerated. When the applied patch changes a finding, number, or scope that an abstract states, it also quotes each abstract sentence the patched text now contradicts, so the author can approve an abstract target in the next round or run `abstract-only`. In pipeline runs the integrity gate's C2 check also compares every abstract with the body.

---

