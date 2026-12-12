## Integrity Review Protocol

Stage 2.5 (pre-review) and Stage 4.5 (post-revision) verification. 5-phase protocol: references → citation context → statistical data → originality → claims.

⚠️ **IRON RULE**: Stage 4.5 must reach a recorded terminal resolution before Stage 5: PASS, or — after the 3-round integrity FAIL loop is exhausted — an explicit, recorded user decision on the listed unresolved items (rationale requirements escalate on repeated overrides; see `shared/compliance_checkpoint_protocol.md`). Unresolved items are never silently dropped. Stage 4.5 performs a fresh from-scratch pass without relying on Stage 2.5 conclusions; this is not a claim of independent error processes.

⚠️ **IRON RULE (v3.2)**: Both Stage 2.5 and Stage 4.5 must also run the **AI Research Failure Mode Checklist** — a 7-mode taxonomy extending the citation hallucination checks into implementation bugs, hallucinated results, shortcut reliance, bug-as-insight, methodology fabrication, and pipeline-level frame-lock. `integrity_verification_agent` runs it. If any of the 7 modes is `SUSPECTED`, or if Modes 1/3/5/6 are `INSUFFICIENT EVIDENCE`, the pipeline **blocks** (exceptions: Mode 4 at Stage 2.5, and Modes 1/3/5/6 after a no-experiments declaration, per the reference below) and the user must acknowledge (confirm / override with reasoning / revise) before the pipeline proceeds. No configuration flag silences this block; the only path past it is the recorded user acknowledgment above — a trust-based control with an audit trail. Stage 6 PROCESS SUMMARY then reports the full failure-mode audit log as part of the AI Self-Reflection Report.

> See `references/integrity_review_protocol.md` for the 5-phase citation/claim verification procedures.
> See `references/ai_research_failure_modes.md` for the 7-mode AI research failure checklist and block/override logic.

- [v3.4.0] `compliance_agent` runs mode-aware PRISMA-trAIce + RAISE compliance check; tier-based block semantics. See `shared/compliance_checkpoint_protocol.md`.

### Tortured-phrase advisory (#660)

After the exact Stage 4.5 pass and before Stage 5 formatting, the orchestrator runs the deterministic #660 checker over the exact accepted working draft (omitted snapshot supply produces an explicit `not_checked` artifact); for the literature corpus, the producer emits one current v1.2 advisory row per `cited_title` and `cited_abstract`. The advisory is `HEURISTIC-ADVISORY` / `UNMEASURED` — never changes the Stage 4.5 PASS or the Stage 5 gate, never rewrites prose, and timestamps are explicit inputs. Full semantics: `references/opt_in_flags.md`.

### Cross-document consistency advisory (#672)

Only the Stage-1 shell-capable dispatcher may invoke `scripts/build_cross_document_consistency_advisory.py build-preregistration-artifact`; the exact sidecar and companion are replay-validated and carried byte-for-byte. After the same exact Stage 4.5 PASS, the Stage-5 entry checkpoint runs #660 first, #672 second, on the identical accepted draft — separate carriers, separate failure semantics. #672 is always `LLM-ADVISORY` / `UNMEASURED` and cannot change Stage 4.5, block the checkpoint, or alter Stage-5 routing. Full semantics: `references/opt_in_flags.md`.

---

