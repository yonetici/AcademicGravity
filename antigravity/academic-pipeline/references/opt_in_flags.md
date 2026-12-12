<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md preamble — the opt-in flag paragraphs (ARS_PASSPORT_RESET / ARS_AUDIT_ARTIFACT_GATE / ARS_CLAIM_AUDIT) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->
<!-- The SKILL.md body keeps a pointer summary; the relocated flag paragraphs follow. -->

**v3.6.3 (opt-in):** Set `ARS_PASSPORT_RESET=1` to promote FULL and MANDATORY checkpoints to context-reset boundaries. Use `resume_from_passport=<hash>` in a fresh session to continue from the recorded stage. See [`references/passport_as_reset_boundary.md`](references/passport_as_reset_boundary.md).

**#925 (opt-in):** Set `ARS_AUDIT_ARTIFACT_GATE=1` to enable the v3.6.7 Audit Artifact Gate, which has you run `scripts/run_codex_audit.sh` outside the session at each transition after a `synthesis_agent`, `research_architect_agent` (survey-designer), or `report_compiler_agent` (abstract-only) deliverable; the wrapper sends that deliverable to an external model. The variable is configuration, not consent: the gate runs only after the user agrees for the run under the consent boundary in [`shared/cross_model_verification.md`](shared/cross_model_verification.md). Off by default; the Stage 2.5 and 4.5 integrity gates run either way. See `agents/pipeline_orchestrator_agent.md` § 3.5.

**v3.8 (opt-in):** Set `ARS_CLAIM_AUDIT=1` to enable the L3 claim-faithfulness audit gate at the Stage 4 → Stage 5 transition (in pipeline runs it first runs at Stage 4.5, so a finding can still be corrected; #929). When the flag is set, the orchestrator dispatches `claim_ref_alignment_audit_agent` after the v3.7.1 Cite-Time Provenance Finalizer and before `formatter_agent`'s hard gate. The audit emits `claim_audit_results[]` + `uncited_assertions[]` + `claim_drifts[]` + `constraint_violations[]` + `audit_sampling_summaries[]` aggregates per the 8-row matrix; HIGH-WARN classes gate-refuse output via the formatter REFUSE rules 6-10. Default OFF for v3.8.0 — ramp-on plan deferred to post-calibration evidence (spec §5 mode flag rationale). See `agents/claim_ref_alignment_audit_agent.md` and the orchestrator §3.6 prose.

<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Opt-in Inquiry Branch Ledger (#743 alpha) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->
<!-- The SKILL.md body keeps a pointer summary with the advisory invariant; the relocated section body follows. -->

`ARS_INQUIRY_LEDGER=1` enables the bounded
`inquiry-branch-ledger/1.0` memory surface. Unset or `0` emits no ledger
artifact, pointer, prompt, or summary. Even when enabled, one linear branch
does not materialize a ledger; the second recorded branch is the first lawful
publication point.

The orchestrator owns the interaction surface and the deterministic runtime
`scripts/inquiry_branch_ledger.py` owns validation, replay, append,
profile-budget checks, pointer binding, and crash recovery. Replay receives the
exact profile file for every ledger binding; it never substitutes a current
fallback for missing historical bytes. AI facets enter `parked` and can become
author-owned only through an explicit origin-bound adoption receipt. Reopening
marks only author-recorded first-degree artifacts stale and never rewrites
them.

Render the runtime's compact summary only at the Stage 1 design-freeze
checkpoint, the Stage 2.5 and 4.5 MANDATORY checkpoints, or immediately after
a recorded reopen-condition signal. With the flag off or at most one branch,
omit the block completely. Every shown interaction offers `skip`, `off`, and
reset-to-simple-path; these hide future surfaces without deleting the ledger.
The summary is advisory state memory and never changes an integrity verdict or
checkpoint requirement. Full protocol and crash semantics:
`docs/design/2026-08-17-743-inquiry-branch-ledger-design.md`.

<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Tortured-phrase advisory (#660) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->
<!-- The SKILL.md body keeps a summary carrying the lint-pinned advisory invariants; the relocated detail follows. -->

After the exact Stage 4.5 pass and immediately before Stage 5 formatting, the orchestrator runs the deterministic #660 checker over the exact accepted working draft using an explicit user-supplied or synthetic-fixture snapshot and detached manifest bound to the raw snapshot SHA-256; omitted supply produces an explicit `not_checked` artifact. The path ships no native PPS content/importer/fetcher or redistributed phrase list and uses no live model, external API, human or model judge, or ambient clock; timestamps are explicit inputs. Its own-draft result is `HEURISTIC-ADVISORY` / `UNMEASURED`, never changes the Stage 4.5 PASS or Stage 5 gate, never rewrites prose, and must be re-run only after a revision has re-entered the existing integrity/screen sequence.

For the literature corpus, a non-in-place producer emits one current v1.2 advisory row per `cited_title` and `cited_abstract`; a missing abstract remains explicitly `not_checked` / `unresolved` with `ABSTRACT_MISSING`. Downstream consumers are read-only and compose every row into the one existing `Bibliographic Integrity Advisories` section. The advisory mints no marker, triggers no terminal policy, gate, finalizer promotion, ranking, citation rewrite, or replacement text, and supports no clean-draft, origin, papermill, contextual-validity, publisher-acceptance, or matcher-accuracy claim.

<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Cross-document consistency advisory (#672) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->
<!-- The SKILL.md body keeps a summary with the LLM-ADVISORY invariant; the relocated detail follows. -->

The Stage-1 shell-capable dispatcher is the only consumer that may invoke
`scripts/build_cross_document_consistency_advisory.py
build-preregistration-artifact`. The non-shell research architect supplies only
the caller declaration and named companion handle. The resulting exact sidecar
and provided companion are replay-validated and carried byte-for-byte through
every handoff. Omission, silent substitution, template replacement, or digest
repair is invalid.

After the same exact Stage 4.5 PASS, the single mandatory Stage-5 entry
checkpoint runs #660 first and #672 second. Both bind the identical accepted
draft; #660 `input_binding.artifact.artifact_id/artifact_sha256` must equal #672
`input_binding.accepted_draft_artifact_id/accepted_draft_sha256`. They remain
separate carriers with separate failure semantics: preserve a schema-valid #660
degraded artifact on exit 1; a #672 contract/runtime failure writes no artifact
and records only bounded `ADVISORY_UNAVAILABLE:<CODE>`.

#672 is always `LLM-ADVISORY` / `UNMEASURED`. It has no score, pass/fail, gate,
readiness, authorization, ClaimIntent, rewrite, consent/protocol duplicate, or
clean/agreement meaning. It cannot change Stage 4.5, block or delay the existing
checkpoint, or alter Stage-5 routing after user confirmation. A manuscript
revision stales both advisories and must re-enter integrity before #660 and #672
rerun, in that order, against the new accepted bytes.

<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Cross-run Adjudication Activity (#673; opt-in advisory side channel) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->
<!-- The SKILL.md body keeps a pointer summary with the never-enters-a-gate invariant; the relocated section body follows. -->

The state tracker section "Adjudication-activity metadata" is the single
producer/state authority. Each run receives one stable explicit `run_id`.
Structured handlers first durably apply their existing author-choice,
compliance-override, explicit-request, or MANDATORY-checkpoint routing/state
effect and only then best-effort append a data-minimized binding to the
five-row `pending_adjudication_activity_bindings[]` inventory. A refused
MANDATORY skip leaves state unchanged before the optional receipt stores
`skip_refused`. Author groups use `artifact_group_stage` and may preserve both
Stage 3 and Stage 3-prime; receipt stages use the complete Stage 1-through-6
closed enum, with no Stage 0. Compliance permits a plain report-only
captured-zero group and requires the paired action receipt only for a fully
qualifying override.

Terminal behavior is unchanged and runs first. After the completed/aborted
state is durable, and only for a user-selected local store, the orchestrator
passes explicit state/artifact-root paths and the explicit pending five rows to
`seal_terminal_inventory(state_path, artifact_root, pending_bindings)`, then
best-effort runs sealed-inventory `build-input`, idempotent `append-run`, and
optional `render`. The helper computes hashes; it does not read pending state,
accept caller hashes, infer sources, or scan. Root `run_id` plus sealed root
`adjudication_activity_sources` are exact authority. Any activity failure is an
advisory diagnostic and cannot affect the already-durable terminal outcome.

Activity data never enters a Material Passport, handoff, Process Record,
reviewer/model/observer/compliance input, gate, verdict, checkpoint input, or
stage transition. No live model, judge, eval, network/API, ambient clock,
directory scan, or glob participates. Full details and frozen receipt schemas
remain in `docs/design/2026-08-10-673-cross-run-adjudication-activity-spec.md`
and `shared/contracts/activity/`.
