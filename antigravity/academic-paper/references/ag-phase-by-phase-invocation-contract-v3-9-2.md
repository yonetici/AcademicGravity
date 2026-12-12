## Phase-by-phase Invocation Contract (v3.9.2)

academic-paper pipeline runs in 8 phases (Phase 0 intake → 7 formatting). Two invocation modes:

**Mode A — orchestrator-driven (default):** `pipeline_orchestrator_agent` (in `academic-pipeline` skill) runs all phases end-to-end with state tracking via Material Passport. As `academic-pipeline` Stage 2, a full run stops after Phase 6; Phase 7 formatting runs at pipeline Stage 5.

**Mode B — phase-by-phase (cross-session resume):** User invokes one agent per phase across sessions for long-running projects. Common pattern: write the draft in one session, return next week to citation-check / abstract / peer-review independently.

In Mode B, **single-phase agents (Bucket A per `docs/design/2026-05-18-ars-v3.9.2-agent-phase-classification.md`) stay strictly within their assigned phase for writes**. The 7 Bucket A agents in academic-paper are: `literature_strategist` (P1), `structure_architect` (P2), `draft_writer` (P4/P6 per invocation), `citation_compliance` (P5a), `abstract_bilingual` (P5b), `peer_reviewer` (P6), `formatter` (P7). Reads from upstream phases are allowed.

Multi-phase agents (Bucket B: `argument_builder` P3+Plan, `visualization` P4+P7) do exactly the work specified by the caller's invocation for that phase — no extension to other phases in the same call. The v3.6.6 generator-evaluator contract below additionally constrains `draft_writer` and `peer_reviewer` sub-phase behavior (Phase 4a/4b, Phase 6a/6b).

Routing into Mode B requires explicit user signal — `/ars-<mode>` slash command or `[direct-mode]` prefix. Ambiguous cross-phase input defaults to clarification per the routing core near the top of this file (Step 2) + `shared/references/intent_clarification_protocol.md`.

**Enforcement (v3.9.2):** Phase Boundary blocks on Bucket A agents + advisory verifier (`scripts/check_pipeline_integrity.py`) + a PreToolUse write-scope guard that applies only to Bucket A roles dispatched as separate subagents of their own agent type in an install that wires the hook (the plugin install); roles run inline in the main session by default, where only the prompt-level blocks apply (#134 rescope, PR #294; #973). Multi-phase envelope remains forward-scope (#134 Slices 3-5).

## v3.6.6 Generator-Evaluator Contract Protocol

> **Applies to `academic-paper full` mode only.** The nine non-full modes and `rebuttal-audit` do not invoke this protocol; the in-pair Phase 6 evaluator and the Stage 3 `academic-paper-reviewer` panel are different review layers.
> v3.6.6 splits Phase 4 (writer) and Phase 6 (in-pair evaluator) into paper-blind / paper-visible call pairs (4a / 4b / 6a / 6b) gated by the `writer_full` and `evaluator_full` contracts: pre-commitment calls never see the draft, all dynamic output travels in user content via data delimiters, per-phase output lints gate each call, and a twice-failed lint emits `[GENERATOR-PHASE-ABORTED]` and routes to user intervention.
> Full protocol — four-call structure, system-prompt vs user-content discipline, schema-field vs runtime-emission distinction, output lints, single-agent unusable handling, operational monitor, cross-session resume scope — is in `references/generator_evaluator_contract_overview.md`; read it before running `academic-paper full` mode.

