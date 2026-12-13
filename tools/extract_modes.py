#!/usr/bin/env python3
"""Progressive-disclosure section extractor for the Antigravity distribution.

Implements the cut-and-paste plan of `audit/2-prompt-auditor.md` §1.3
(prompt-auditor cut-and-move plan, port v1.1.0): the protocol-detail sections are
moved OUT of the five SKILL.md bodies into reference files, the bodies keep
short pointer lines (each containing the backticked `references/...` path),
and IRON RULEs, checkpoints, mode tables, and the routing core stay in the
bodies.

Guarantees
----------
* Locates every section BY HEADING LINE (never by line number), so the
  frontmatter/notice offset difference between upstream and the packaged
  SKILL.md files does not matter.
* Moved text is preserved BYTE-FOR-BYTE: each new/updated reference file is
  the moved lines verbatim, preceded only by a 2-line provenance comment.
* Idempotent and deterministic: on a second run every move detects its
  already-applied state (its sentinel text is gone from the body and the
  pointer is present), prints "already applied", and changes nothing.
* Refreshes `antigravity/manifest.patches.json`: one entry per changed/new
  file under `files` (upstream_md5 / patched_md5 / patches, plus
  "new_file": true and upstream_md5 null for files without an upstream
  counterpart), leaving existing records untouched, and registers the new
  patch ids with short rationales under `patches`.

Usage:
    python tools/extract_modes.py [--dist antigravity] [--dry-run]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
UPSTREAM = REPO / "upstream"
SKILLS = ("academic-paper", "academic-paper-reviewer", "academic-pipeline",
          "deep-research", "sr-screener")

RFN_START = ("prefix",
             "The canonical copy of the block below is `shared/references/review_form_note.md`")
RFN_END = ("exact", "<!-- review-form-note:end -->")

# Provenance headers: exactly two comment lines, per the cut-list rules.
PROV_CONTRACT = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper/SKILL.md § \"v3.6.6 Generator-Evaluator Contract Protocol\" (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- Cross-references inside this text to § \"Single-agent generator unusable handling\" resolve to the subsection below; references to § \"Known limitations\" point at the section that remains in the SKILL.md body. -->",
)
PROV_REVISION = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper/SKILL.md § \"Revision Mode Patch Protocol (#390)\" mechanism paragraphs (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps the section heading, a pointer to this file, and the #1068 / #936 delivery paragraphs; the relocated mechanism text follows. -->",
)
PROV_MODE_DETAILS_A = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper/SKILL.md § Operational Modes — the disclosure dispatch contract and the acronym-check (#849) report-routing paragraphs (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps the mode tables and a pointer summary; the relocated detail follows. -->",
)
PROV_MODE_DETAILS_B = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper/SKILL.md § Quick Mode Selection Guide — the committee-correspondence routing paragraph (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a routing summary pointing at the shared committee_correspondence_protocol.md gate; the relocated paragraph follows. -->",
)
PROV_MODE_DETAILS_C = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper/SKILL.md § Citation-Check Mode — the deliverable and per-style output rules (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps the section heading and a pointer summary; the relocated output rules follow. -->",
)
PROV_MODE_DETAILS_D = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper/SKILL.md § Rebuttal-Audit Mode — the \"What it produces\" output list (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps the input gate, the integrity-boundary IRON RULE, and the re-review boundary; the relocated output list follows. -->",
)
PROV_ATTACHMENTS = (
    "<!-- Provenance: relocated byte-for-byte from academic-paper-reviewer/SKILL.md § Orchestration Workflow — the four decision-letter attachment protocols (#849, #1001, #1002, #1108) and the author letter (#1078) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a pointer summary; cross-references to these § headings resolve to the headings preserved below. -->",
)
PROV_OPT_IN_FLAGS = (
    "<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md preamble — the opt-in flag paragraphs (ARS_PASSPORT_RESET / ARS_AUDIT_ARTIFACT_GATE / ARS_CLAIM_AUDIT) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a pointer summary; the relocated flag paragraphs follow. -->",
)
PROV_OPT_IN_LEDGER = (
    "<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Opt-in Inquiry Branch Ledger (#743 alpha) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a pointer summary with the advisory invariant; the relocated section body follows. -->",
)
PROV_OPT_IN_660 = (
    "<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Tortured-phrase advisory (#660) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a summary carrying the lint-pinned advisory invariants; the relocated detail follows. -->",
)
PROV_OPT_IN_672 = (
    "<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Cross-document consistency advisory (#672) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a summary with the LLM-ADVISORY invariant; the relocated detail follows. -->",
)
PROV_OPT_IN_673 = (
    "<!-- Provenance: relocated byte-for-byte from academic-pipeline/SKILL.md § Cross-run Adjudication Activity (#673; opt-in advisory side channel) (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- The SKILL.md body keeps a pointer summary with the never-enters-a-gate invariant; the relocated section body follows. -->",
)
PROV_METHOD_WEAK = (
    "<!-- Provenance: relocated byte-for-byte from deep-research/SKILL.md § Three-Way Scan Mode — the #916 per-source method-weaknesses block (progressive-disclosure cut list, audit/2-prompt-auditor.md §1.3; Antigravity port v1.1.0, upstream v3.24.5). -->",
    "<!-- Upstream keeps the canonical copy in its repo-level shared references folder (not bundled in this distribution); this file is the packaged canonical copy for deep-research. -->",
)

OP1_REPL = """
> **Applies to `academic-paper full` mode only.** The nine non-full modes and `rebuttal-audit` do not invoke this protocol; the in-pair Phase 6 evaluator and the Stage 3 `academic-paper-reviewer` panel are different review layers.
> v3.6.6 splits Phase 4 (writer) and Phase 6 (in-pair evaluator) into paper-blind / paper-visible call pairs (4a / 4b / 6a / 6b) gated by the `writer_full` and `evaluator_full` contracts: pre-commitment calls never see the draft, all dynamic output travels in user content via data delimiters, per-phase output lints gate each call, and a twice-failed lint emits `[GENERATOR-PHASE-ABORTED]` and routes to user intervention.
> Full protocol — four-call structure, system-prompt vs user-content discipline, schema-field vs runtime-emission distinction, output lints, single-agent unusable handling, operational monitor, cross-session resume scope — is in `references/generator_evaluator_contract_overview.md`; read it before running `academic-paper full` mode.
"""

OP2_REPL = """
In revision mode, `draft_writer_agent` does NOT re-emit the complete paper. The round runs **anchorize → patch → deterministic apply → finalizer**, confining the regeneration surface to the blocks the revision explicitly touches (DELEGATE-52 blast-radius containment). The full protocol — artifact and naming conventions, authority binding, patch schema, Mode B command sequence, apply/replay semantics, and the revision-evidence bundle — is `references/revision_patch_protocol.md`; read it before running a revision round. Orchestrated runs follow `pipeline_orchestrator_agent.md` § Revision-Round Patch Sequencing.
"""

OP3_REPL = """### Review-form note (#921)

The canonical review-form note — its two trigger points (the author selects `lit-review` mode, or confirms the research question), the when-not-to-show and how-to-show rules, the after-the-reply handling, and the verbatim English / Traditional Chinese note text — lives in `shared/references/review_form_note.md`. When a trigger point fires, read that file and follow it exactly; the body copy was relocated there (progressive disclosure, port v1.1.0), and `scripts/check_review_form_note_sync.py` verifies the canonical file.
"""

OP4A_REPL = """**Disclosure dispatch contract (summary):** when mode=`disclosure`, agent 9 takes its standalone branch and MUST load `references/disclosure_mode_protocol.md` before producing text; the protocol selects the venue-database or policy-anchor path and owns all halt/render decisions. The full dispatch contract and the acronym-check (#849) report routing are specified in `references/mode_selection_guide.md` § "Mode output and dispatch details".
"""

OP4B_REPL = """**Committee-correspondence routing (summary):** when the comments may come from a research-ethics or human-subjects protection review, load `references/committee_correspondence_protocol.md`; its Activation gate decides which comments the `revision-coach` committee variant covers and what to quote from the user, and comments the gate excludes take normal `revision-coach` (#854, #907). Full routing rules: `references/mode_selection_guide.md` § "Mode output and dispatch details".
"""

OP4C_REPL = """
Before auditing, load `agents/citation_compliance_agent.md`. The deliverable is the Citation Audit Report — the errors found, the Corrected Reference List, and each in-text correction with its location and exact replacement — with the per-style Report-Only rules for Chicago 17th, MLA 9th, IEEE, and Vancouver. Full output rules (including the APA 7 Chinese-citation locale checks and the Auto-correct boundary): `references/mode_selection_guide.md` § "Mode output and dispatch details".
"""

OP4D_REPL = """**What it produces (summary):** a per-comment coverage table, a gap list, risk flags, and advisory improvement suggestions — the full output definition is in `references/mode_selection_guide.md` § "Mode output and dispatch details".
"""

OP5_REPL = """The four advisory decision-letter attachments and the author letter are specified in `references/decision_letter_attachments.md`:

- **Acronym check attachment (#849)** — append the `scripts/check_acronyms.py` report, unchanged, as the letter's last write.
- **Suggested-reference check attachment (#1001)** — `scripts/verify_panel_recommendations.py` over the saved Phase 2 reports of the seats that ran, before the acronym attachment.
- **Reviewer claim check attachment (#1002)** — the `scripts/audit_panel_claims.py` prompt/render round through one tool-less subagent, before the acronym attachment.
- **Retraction check attachment (opt-in, advisory, #1108)** — user-supplied DOI list only: dry run first, live lookup only after the user says to.
- **Author letter (#1078)** — after the package is complete, a separate author-language letter from the package, the Phase 0 Coverage section, and the Phase 2 reports by `templates/author_letter_template.md`, validated with `scripts/check_author_letter.py`.

No call that writes this round's decision, roadmap, or Editorial Decision Letter sees these advisory reports; no weakness, consensus item, revision, or roadmap entry comes from them, and they ask for no reply.
"""

OP6_REPL = """
When the caller supplies the author-confirmed #683 `ReviewTargetContext`, this skill consumes one unchanged pointer-only `ReviewCriteriaBindingManifest` per target review — never a target resolved from the manuscript, reviewer preference, or model memory; the normative lifecycle (paper-content-blind Phase 1 payload with role markers, Phase 2 applicability, the single `external_panel` receipt, and the `criteria_binding_unavailable` disclosure when no binding is resolved) is `shared/references/review_criteria_consumer_protocol.md`.
"""

OP7_REPL = """
In ordinary `full` reviews with cross-model verification active for the session (`ARS_CROSS_MODEL` configured AND the user's explicit consent — the env var is configuration, not consent), Reviewer 2 runs on the cross-model family: a substrate swap inside the fixed five-seat panel, never the retired 6th-reviewer design. Calibration is the explicit exception with its own single-call transport. Seat-level observations are recorded and replay-validated as `review-panel-provenance/1.0` before synthesis. Authority: `shared/cross_model_verification.md` § Cross-Model Reviewer Track, with the two-call sprint-contract split in `references/sprint_contract_protocol.md` and the provenance semantics in `references/review_panel_provenance_protocol.md`.
"""

OP8_REPL = """
All reviewer modes that ship with contracts run two-call Phase 1 (paper-content-blind) + Phase 2 (paper-visible) orchestration under Schema 13.2 sprint contracts; `scripts/check_phase_conformance.py` and `scripts/check_panel_synthesis.py` enforce conformance and the DA-CRITICAL terminal gate around synthesis. The full hard-gate protocol — per-mode contracts, the reduced `methodology_focus` panel, and the reserved modes — is `references/sprint_contract_protocol.md`.
"""

OP9_REPL = """**Opt-in flags (v3.6.3 / #925 / v3.8):** `ARS_PASSPORT_RESET=1` (checkpoint-to-boundary promotion; resume with `resume_from_passport=<hash>`), `ARS_AUDIT_ARTIFACT_GATE=1` (external audit-artifact gate at stage transitions), and `ARS_CLAIM_AUDIT=1` (L3 claim-faithfulness audit at the Stage 4 → 5 transition) are configuration, not consent. Exact gate semantics and dispatch points: `references/opt_in_flags.md`.
"""

OP10_REPL = """
`ARS_INQUIRY_LEDGER=1` enables the bounded `inquiry-branch-ledger/1.0` memory surface — unset or `0` emits nothing, and even enabled, the second recorded branch is the first lawful publication point. `scripts/inquiry_branch_ledger.py` owns validation, replay, append, and crash recovery; the compact summary renders only at the Stage 1 design-freeze, Stage 2.5/4.5 MANDATORY checkpoints, or after a reopen signal (advisory only — never changes a verdict or checkpoint requirement). Full protocol: `references/opt_in_flags.md`.
"""

OP11_REPL = """
After the exact Stage 4.5 pass and before Stage 5 formatting, the orchestrator runs the deterministic #660 checker over the exact accepted working draft (omitted snapshot supply produces an explicit `not_checked` artifact); for the literature corpus, the producer emits one current v1.2 advisory row per `cited_title` and `cited_abstract`. The advisory is `HEURISTIC-ADVISORY` / `UNMEASURED` — never changes the Stage 4.5 PASS or the Stage 5 gate, never rewrites prose, and timestamps are explicit inputs. Full semantics: `references/opt_in_flags.md`.
"""

OP12_REPL = """
Only the Stage-1 shell-capable dispatcher may invoke `scripts/build_cross_document_consistency_advisory.py build-preregistration-artifact`; the exact sidecar and companion are replay-validated and carried byte-for-byte. After the same exact Stage 4.5 PASS, the Stage-5 entry checkpoint runs #660 first, #672 second, on the identical accepted draft — separate carriers, separate failure semantics. #672 is always `LLM-ADVISORY` / `UNMEASURED` and cannot change Stage 4.5, block the checkpoint, or alter Stage-5 routing. Full semantics: `references/opt_in_flags.md`.
"""

OP13_REPL = """
Each run receives one stable explicit `run_id`; handlers first durably apply their routing/state effect, then best-effort append a data-minimized binding to the five-row `pending_adjudication_activity_bindings[]` inventory. Terminal behavior is unchanged and runs first; the sealed-inventory helper runs only against a user-selected local store after the state is durable, and any activity failure is an advisory diagnostic. Activity data never enters a Material Passport, handoff, gate, verdict, or stage transition. Full spec: `references/opt_in_flags.md`.
"""

OP14_REPL = """The WHAT field's method weaknesses follow the canonical per-source rules in `references/per_source_method_weaknesses.md` (#916): information only — nothing here blocks, gates, scores, or asks the scholar a question.
"""

# --- Op table ---------------------------------------------------------------
# Each op: skill, unique sentinels (chunk-only text that leaves the body),
# one or more regions (start/end predicates, include flags), an optional pick
# filter for the chunk lines, a target file (mode "new" | "append" | None for
# pure drops whose content already exists canonically), a 2-line provenance
# header, and the replacement body text.
OPS = [
    dict(
        id="OP1 contract protocol -> generator_evaluator_contract_overview.md",
        skill="academic-paper",
        sentinels=["### Four-call structure"],
        regions=[dict(start=("exact", "## v3.6.6 Generator-Evaluator Contract Protocol"),
                      end=("exact", "## Known limitations"),
                      include_start=False, include_end=False)],
        target="references/generator_evaluator_contract_overview.md", mode="new",
        prov=PROV_CONTRACT, replacement=OP1_REPL, patches=["PD1"],
    ),
    dict(
        id="OP2 revision patch mechanism -> revision_patch_protocol.md (append)",
        skill="academic-paper",
        sentinels=["**Anchorize** the draft"],
        regions=[dict(start=("exact", "## Revision Mode Patch Protocol (#390)"),
                      end=("prefix", "**Citation check after revision (#1068).**"),
                      include_start=False, include_end=False)],
        target="references/revision_patch_protocol.md", mode="append",
        prov=PROV_REVISION, replacement=OP2_REPL, patches=["PD2"],
    ),
    dict(
        id="OP3a review-form-note drop (academic-paper; canonical exists)",
        skill="academic-paper",
        sentinels=["<!-- review-form-note:begin -->"],
        regions=[dict(start=RFN_START, end=RFN_END, include_start=True, include_end=True)],
        target=None, mode=None, canonical="shared/references/review_form_note.md",
        prov=None, replacement=OP3_REPL, patches=["PD3"],
    ),
    dict(
        id="OP3b review-form-note drop (deep-research; canonical exists)",
        skill="deep-research",
        sentinels=["<!-- review-form-note:begin -->"],
        regions=[dict(start=RFN_START, end=RFN_END, include_start=True, include_end=True)],
        target=None, mode=None, canonical="shared/references/review_form_note.md",
        prov=None, replacement=OP3_REPL, patches=["PD3"],
    ),
    dict(
        id="OP4a disclosure contract + acronym check -> mode_selection_guide.md (append)",
        skill="academic-paper",
        sentinels=["It does not run normal Phase 7 formatting"],
        regions=[dict(start=("prefix", "**Disclosure dispatch contract:**"),
                      end=("exact", "### Quick Mode Selection Guide"),
                      include_start=True, include_end=False)],
        target="references/mode_selection_guide.md", mode="append",
        prov=PROV_MODE_DETAILS_A, replacement=OP4A_REPL, patches=["PD4"],
    ),
    dict(
        id="OP4b committee-correspondence routing -> mode_selection_guide.md (append)",
        skill="academic-paper",
        sentinels=["do not infer official authority"],
        regions=[dict(start=("prefix", "**Committee-correspondence routing:**"),
                      end=("exact", "### Review-form note (#921)"),
                      include_start=True, include_end=False)],
        target="references/mode_selection_guide.md", mode="append",
        prov=PROV_MODE_DETAILS_B, replacement=OP4B_REPL, patches=["PD4"],
    ),
    dict(
        id="OP4c citation-check output rules -> mode_selection_guide.md (append)",
        skill="academic-paper",
        sentinels=["Latin-script alphabetical checklist"],
        regions=[dict(start=("exact", "## Citation-Check Mode"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target="references/mode_selection_guide.md", mode="append",
        prov=PROV_MODE_DETAILS_C, replacement=OP4C_REPL, patches=["PD4"],
    ),
    dict(
        id="OP4d rebuttal-audit output list -> mode_selection_guide.md (append)",
        skill="academic-paper",
        sentinels=["Per-comment coverage table — every reviewer concern marked"],
        regions=[dict(start=("exact", "**What it produces:**"),
                      end=("prefix", "**IRON RULE — integrity boundary"),
                      include_start=True, include_end=False)],
        target="references/mode_selection_guide.md", mode="append",
        prov=PROV_MODE_DETAILS_D, replacement=OP4D_REPL, patches=["PD4"],
    ),
    dict(
        id="OP5 decision-letter attachments + author letter -> decision_letter_attachments.md",
        skill="academic-paper-reviewer",
        sentinels=["appends the printed report, unchanged, under `## Attachment: Acronym Check"],
        regions=[dict(start=("exact", "### Acronym check attachment (#849)"),
                      end=("exact", "### Review-target criteria binding (#684)"),
                      include_start=True, include_end=False)],
        target="references/decision_letter_attachments.md", mode="new",
        prov=PROV_ATTACHMENTS, replacement=OP5_REPL, patches=["PD5"],
    ),
    dict(
        id="OP6 #684 criteria binding -> review_criteria_consumer_protocol.md pointer",
        skill="academic-paper-reviewer",
        sentinels=["parallel_conflicts[]"],
        regions=[dict(start=("exact", "### Review-target criteria binding (#684)"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target=None, mode=None, prov=None, replacement=OP6_REPL, patches=["PD6"],
    ),
    dict(
        id="OP7 cross-model reviewer track -> cross_model_verification pointer",
        skill="academic-paper-reviewer",
        sentinels=["NOT the retired 6th-reviewer design"],
        regions=[dict(start=("exact", "## Cross-Model Reviewer Track (#540)"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target=None, mode=None, prov=None, replacement=OP7_REPL, patches=["PD6"],
    ),
    dict(
        id="OP8 sprint contract hard gate -> sprint_contract_protocol.md pointer",
        skill="academic-paper-reviewer",
        sentinels=["Reserved modes (`reviewer_calibration`, `reviewer_guided`)"],
        regions=[dict(start=("exact", "## v3.6.2 Sprint Contract Hard Gate"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target=None, mode=None, prov=None, replacement=OP8_REPL, patches=["PD6"],
    ),
    dict(
        id="OP9 opt-in flag paragraphs -> opt_in_flags.md",
        skill="academic-pipeline",
        sentinels=["ramp-on plan deferred to post-calibration evidence"],
        regions=[dict(start=("prefix", "**v3.6.3 (opt-in):**"),
                      end=("exact", "**v2.0 Core Improvements**:"),
                      include_start=True, include_end=False)],
        pick=["**v3.6.3 (opt-in):**", "**#925 (opt-in):**", "**v3.8 (opt-in):**"],
        target="references/opt_in_flags.md", mode="new",
        prov=PROV_OPT_IN_FLAGS, replacement=OP9_REPL, patches=["PD7"],
    ),
    dict(
        id="OP10 inquiry branch ledger -> opt_in_flags.md",
        skill="academic-pipeline",
        sentinels=["AI facets enter `parked`"],
        regions=[dict(start=("exact", "## Opt-in Inquiry Branch Ledger (#743 alpha)"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target="references/opt_in_flags.md", mode="append",
        prov=PROV_OPT_IN_LEDGER, replacement=OP10_REPL, patches=["PD7"],
    ),
    dict(
        id="OP11 tortured-phrase advisory detail -> opt_in_flags.md",
        skill="academic-pipeline",
        sentinels=["detached manifest bound to the raw snapshot SHA-256"],
        regions=[dict(start=("exact", "### Tortured-phrase advisory (#660)"),
                      end=("exact", "### Cross-document consistency advisory (#672)"),
                      include_start=False, include_end=False)],
        target="references/opt_in_flags.md", mode="append",
        prov=PROV_OPT_IN_660, replacement=OP11_REPL, patches=["PD7"],
    ),
    dict(
        id="OP12 cross-document consistency advisory detail -> opt_in_flags.md",
        skill="academic-pipeline",
        sentinels=["named companion handle"],
        regions=[dict(start=("exact", "### Cross-document consistency advisory (#672)"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target="references/opt_in_flags.md", mode="append",
        prov=PROV_OPT_IN_672, replacement=OP12_REPL, patches=["PD7"],
    ),
    dict(
        id="OP13 cross-run adjudication -> opt_in_flags.md",
        skill="academic-pipeline",
        sentinels=["accept caller hashes, infer sources, or scan"],
        regions=[dict(start=("exact", "## Cross-run Adjudication Activity (#673; opt-in advisory side channel)"),
                      end=("exact", "---"),
                      include_start=False, include_end=False)],
        target="references/opt_in_flags.md", mode="append",
        prov=PROV_OPT_IN_673, replacement=OP13_REPL, patches=["PD7"],
    ),
    dict(
        id="OP14 method-weaknesses block -> per_source_method_weaknesses.md",
        skill="deep-research",
        sentinels=["Named design and failure condition"],
        regions=[dict(start=("exact", "The WHAT field's method weaknesses follow these rules:"),
                      end=("exact", "<!-- method-weaknesses:end -->"),
                      include_start=True, include_end=True)],
        target="references/per_source_method_weaknesses.md", mode="new",
        prov=PROV_METHOD_WEAK, replacement=OP14_REPL, patches=["PD8"],
    ),
]

PATCH_RATIONALES = {
    "PD1": "academic-paper: v3.6.6 Generator-Evaluator Contract Protocol body section (~1.9k words) relocated byte-for-byte to references/generator_evaluator_contract_overview.md; SKILL.md keeps a <=6-line summary + pointer (audit/2-prompt-auditor.md §1.3 item 1).",
    "PD2": "academic-paper: Revision Mode Patch Protocol mechanism copy relocated to references/revision_patch_protocol.md; SKILL.md keeps heading + pointer; #1068/#936 delivery paragraphs stay in the body (audit item 2).",
    "PD3": "review-form-note (#921) body copies removed from academic-paper + deep-research SKILL.md; canonical shared/references/review_form_note.md remains the single source; check_review_form_note_sync.py ported to PORT-MODE (audit item 3).",
    "PD4": "academic-paper: mode output & dispatch details around the Operational Modes table (disclosure contract, acronym check #849, committee routing, citation-check output rules, rebuttal-audit output list) relocated to references/mode_selection_guide.md; mode tables and IRON RULEs stay in the body (audit item 4).",
    "PD5": "academic-paper-reviewer: 4 decision-letter attachment protocols + author letter (~1.7k words) relocated byte-for-byte to references/decision_letter_attachments.md; body keeps a pointer summary (audit item 5).",
    "PD6": "academic-paper-reviewer: #684 criteria-binding detail, Cross-Model Reviewer Track paragraphs, and Sprint Contract Hard Gate bullets replaced by pointers to shared/references/review_criteria_consumer_protocol.md, shared/cross_model_verification.md and references/sprint_contract_protocol.md (audit item 5).",
    "PD7": "academic-pipeline: opt-in flag paragraphs, Inquiry Branch Ledger (#743), #660/#672 advisory detail, and Cross-run Adjudication (#673) relocated byte-for-byte to references/opt_in_flags.md; bodies keep pointer summaries with the lint-pinned advisory invariants (audit item 6).",
    "PD8": "deep-research: #916 per-source method-weaknesses block relocated byte-for-byte to references/per_source_method_weaknesses.md (packaged canonical copy; upstream keeps shared/references/) (audit item 7).",
    "PD9": "scripts/check_review_form_note_sync.py (5 skill copies) ported to PORT-MODE: a surface without the inline marker pair passes when the canonical file exists and passes RF-1/RF-3; canonical resolution falls back to the skill folder for dist-root invocations.",
}


def md5_of(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines(keepends=True)


def line_matches(line: str, pred: tuple[str, str]) -> bool:
    kind, needle = pred
    body = line.rstrip("\r\n")
    return body == needle if kind == "exact" else body.startswith(needle)


def find_idx(lines: list[str], pred: tuple[str, str], start: int = 0) -> int:
    for i in range(start, len(lines)):
        if line_matches(lines[i], pred):
            return i
    raise LookupError(f"line not found: {pred}")


def strip_blanks(seq: list[str]) -> list[str]:
    out = list(seq)
    while out and not out[0].strip("\r\n"):
        out.pop(0)
    while out and not out[-1].strip("\r\n"):
        out.pop()
    return out


def text_to_lines(text: str) -> list[str]:
    lines = text.splitlines(keepends=True)
    return lines if (not lines or lines[-1].endswith("\n")) else lines[:-1] + [lines[-1] + "\n"]


def body_of(skill_md: Path) -> tuple[str, str]:
    """Return (frontmatter_text, body_text) split at the closing --- fence."""
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    assert lines and lines[0].strip() == "---", f"{skill_md}: missing frontmatter fence"
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    return "".join(lines[:end + 1]), "".join(lines[end + 1:])


def word_count(text: str) -> int:
    return len(text.split())


def chunk_text(op: dict, lines: list[str]) -> str:
    """Extract the op's moved text byte-for-byte from the original lines."""
    parts: list[str] = []
    for region in op["regions"]:
        a = find_idx(lines, region["start"])
        b = find_idx(lines, region["end"], a + 1)
        if not region["include_start"]:
            a += 1
        if region["include_end"]:
            b += 1
        seq = lines[a:b]
        if op.get("pick"):
            seq = [ln for ln in seq if any(ln.startswith(p) for p in op["pick"])]
        joiner = "\n\n" if op.get("pick") else "\n"
        parts.append(joiner.join(strip_blanks([ln.rstrip("\r\n") for ln in seq])))
    return "\n\n".join(parts) + "\n"


def ensure_trailing_blank(new_lines: list[str], idx_after: int, rep_lines: list[str]) -> list[str]:
    out = list(rep_lines)
    following = new_lines[idx_after] if idx_after < len(new_lines) else "\n"
    if following.strip("\r\n") and (not out or out[-1].strip("\r\n")):
        out.append("\n")
    return out


def verify_pointer(body: str, target: str | None, op_id: str) -> bool:
    if target is None:
        return True
    return f"`{target}`" in body


def apply_op(op: dict, dist: Path, dry: bool) -> dict:
    skill = op["skill"]
    skill_md = dist / skill / "SKILL.md"
    fm_text, body = body_of(skill_md)
    before_words = word_count(body)
    applied_all = all(s not in body for s in op["sentinels"])
    result = {"id": op["id"], "skill": skill, "before": before_words, "status": "", "moved_words": 0}

    if applied_all:
        if not verify_pointer(body, op["target"], op["id"]):
            result["status"] = "ERROR: already applied but pointer missing"
            return result
        result["status"] = "already applied"
        result["after"] = before_words
        return result

    lines = body.splitlines(keepends=True)
    # Sanity: every sentinel must occur exactly once in the body and inside a region.
    for s in op["sentinels"]:
        if body.count(s) != 1:
            result["status"] = f"ERROR: sentinel occurs {body.count(s)}x (expected 1): {s[:60]!r}"
            return result

    chunk = chunk_text(op, lines)
    moved_words = word_count(chunk)

    # Byte-preservation check for drop ops: canonical file must already hold the content.
    if op.get("canonical"):
        canon = (dist / skill / op["canonical"]).read_text(encoding="utf-8")
        inner = chunk.split("<!-- review-form-note:begin -->", 1)[1]
        inner = "<!-- review-form-note:begin -->" + inner.split("<!-- review-form-note:end -->", 1)[0] \
            + "<!-- review-form-note:end -->"
        if inner not in canon:
            result["status"] = "ERROR: dropped block not byte-present in canonical file"
            return result

    # Write / append the target file.
    if op["target"] is not None:
        target_path = dist / skill / op["target"]
        if op["mode"] == "new":
            prov = op.get("prov")
            head = (prov[0] + "\n" + prov[1] + "\n\n") if prov else ""
            content = head + chunk
            if not dry and (not target_path.exists()
                            or target_path.read_text(encoding="utf-8") != content):
                target_path.parent.mkdir(parents=True, exist_ok=True)
                target_path.write_text(content, encoding="utf-8")
        else:  # append
            existing = target_path.read_text(encoding="utf-8") if target_path.exists() else ""
            marker = op["prov"][0] if op.get("prov") else None
            if marker and marker in existing:
                pass  # already appended by a previous partial run
            elif not dry:
                addition = ""
                if existing:
                    addition += "" if existing.endswith("\n") else "\n"
                    addition += "\n"
                if marker:
                    addition += marker + "\n" + op["prov"][1] + "\n\n"
                addition += chunk
                target_path.parent.mkdir(parents=True, exist_ok=True)
                with target_path.open("a", encoding="utf-8") as fh:
                    fh.write(addition)

    # Rebuild the body: cut regions bottom-up, insert replacements.
    new_lines = list(lines)
    for region in sorted(op["regions"], key=lambda r: find_idx(lines, r["start"]), reverse=True):
        a = find_idx(lines, region["start"])
        b = find_idx(lines, region["end"], a + 1)
        if not region["include_start"]:
            a += 1
        if region["include_end"]:
            b += 1
        rep_lines = ensure_trailing_blank(new_lines, b, text_to_lines(op["replacement"])) \
            if region is op["regions"][0] else []
        new_lines[a:b] = rep_lines

    new_body = "".join(new_lines)
    for s in op["sentinels"]:
        if s in new_body:
            result["status"] = "ERROR: sentinel still present after cut"
            return result
    if not verify_pointer(new_body, op["target"], op["id"]):
        result["status"] = "ERROR: pointer line missing after cut"
        return result
    if not dry:
        skill_md.write_text(fm_text + new_body, encoding="utf-8")
    result["status"] = "applied"
    result["moved_words"] = moved_words
    result["after"] = word_count(new_body)
    return result


def upstream_for(dist_rel: str) -> Path | None:
    cand = UPSTREAM / dist_rel
    if cand.is_file():
        return cand
    parts = Path(dist_rel).parts
    if len(parts) > 1:
        cand = UPSTREAM.joinpath(*parts[1:])
        if cand.is_file():
            return cand
    return None


def update_manifest(dist: Path, changed: dict[str, list[str]], dry: bool) -> int:
    """Merge {dist_rel: [patch ids]} records into manifest.patches.json."""
    manifest_path = dist / "manifest.patches.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    patches = manifest.setdefault("patches", {})
    new_ids = 0
    for pid, rationale in PATCH_RATIONALES.items():
        if pid not in patches:
            patches[pid] = rationale
            new_ids += 1
    files = manifest.setdefault("files", {})
    for dist_rel in sorted(changed):
        path = dist / dist_rel
        if not path.is_file():
            raise SystemExit(f"manifest: changed file missing on disk: {dist_rel}")
        src = upstream_for(dist_rel)
        rec = {
            "upstream_md5": md5_of(src) if src else None,
            "patched_md5": md5_of(path),
            "patches": sorted(set(changed[dist_rel])),
        }
        if src is None:
            rec["new_file"] = True
        files[dist_rel] = rec
    if not dry:
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                 encoding="utf-8")
    return new_ids


# The exact PORT-MODE content for scripts/check_review_form_note_sync.py,
# byte-identical across rebuilds (the builder regenerates the scripts from
# upstream; apply_sync_port() re-applies this patch deterministically).
PORTED_SYNC_SCRIPT_MD5 = "56cb172f2e40d546a9766f2859eb535e"
PORTED_SYNC_SCRIPT = r'''#!/usr/bin/env python3
"""Review-form note sync lint (#921).

`shared/references/review_form_note.md` holds the canonical review-form note:
the rules for when ARS reminds the author that a literature review can take
several forms, and the fixed note text in English and Traditional Chinese.
This lint keeps each surface's verbatim copy byte-identical to it and checks
that the note offers its options without a default or a ranking.

Checks:
  RF-1  The canonical file holds exactly one begin marker and one end marker,
        each alone on its line, begin before end, around a non-empty block.
  RF-2  Every surface holds exactly one such marker pair, and its block is
        byte-identical to the canonical block, line endings included.
  RF-3  The canonical block holds an English and a Traditional Chinese note
        text. Every non-blank line of each opens with `>`. Each has exactly
        five list items, opening with the five review forms' labels in the
        same order, and its neutrality sentence verbatim;
        no other note line carries a word that ranks, recommends, or
        preselects, or a selection mark.

PORT-MODE (Antigravity progressive disclosure, port v1.1.0): a surface whose
body no longer carries the marker pair is not an error — the note block was
relocated to the canonical file per the cut list in
`audit/2-prompt-auditor.md` §1.3. When every such surface is found, this lint
verifies the canonical file (RF-1 + RF-3) and reports
"PORT-MODE: body block relocated; canonical file verified". The canonical
file resolves against the invocation root first and then against this
script's own skill folder, so both `--root <dist-root>` and the default
skill-folder invocation work. A surface that still carries the marker pair
is byte-compared exactly as upstream (RF-2). A partial removal (a marker
present but the pair malformed) stays a hard error.

Usage:
    python scripts/check_review_form_note_sync.py [--root PATH]

Exit codes: 0 all checks pass; 1 a check failed; 2 a required file is missing.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _skill_lint import extract_marker_block, first_difference  # noqa: E402

CANONICAL = Path("shared/references/review_form_note.md")
SURFACES = (
    Path("deep-research/SKILL.md"),
    Path("academic-paper/SKILL.md"),
)
BEGIN = "<!-- review-form-note:begin -->"
END = "<!-- review-form-note:end -->"
PORT_MODE_MSG = "PORT-MODE: body block relocated; canonical file verified"

NOTE_HEADINGS = ("**Note text (English):**", "**Note text (Traditional Chinese):**")
# The exact bold label that opens each option line, per note language, in order.
OPTIONS = (
    ("**Systematic review**:", "**系統性回顧（systematic review）**："),
    ("**Scoping review**:", "**範疇回顧（scoping review）**："),
    ("**Narrative or integrative review**:", "**敘事或整合性回顧（narrative / integrative review）**："),
    ("**Rapid review**:", "**快速回顧（rapid review）**："),
    ("**No formal review**:", "**不做正式回顧**："),
)
# The one line per note that says there is no default, recommendation, or
# ranking. It must be present verbatim, and it is the only note line allowed to
# use those words.
NEUTRALITY = (
    "> ARS does not choose this for you. There is no default and no recommendation, "
    "and the order below is not a ranking.",
    "> 這件事由你決定，ARS 不替你選。下列選項沒有預設、沒有推薦，排列順序也不代表高下。",
)
LIST_ITEM = re.compile(r"^>\s*(?:[-*+]|\d+[.)])\s")
RANKING_WORDS = re.compile(
    r"\b(?:recommend\w*|default\w*|best|prefer\w*|suggest\w*|ideal\w*|should|most|least|"
    r"better|optimal\w*|advis\w*)\b|推薦|建議|預設|最|首選|應該|較適合|更好|優先",
    re.IGNORECASE,
)
SELECTION_MARK = re.compile(r"\[[ xX✓✔]\]|[☑☒✅✔✓★⭐←]|\(\*\)")


def note_lines(block: str, heading: str) -> list[str] | None:
    """Return the non-blank lines of the note text under `heading`, up to the
    next note-text heading, or None when the heading is missing. Line
    terminators are dropped here; RF-2 compares the raw bytes."""
    lines = [line.rstrip("\r") for line in block.split("\n")]
    if heading not in lines:
        return None
    note = []
    for line in lines[lines.index(heading) + 1:]:
        if line.startswith("**Note text"):
            break
        if line.strip():
            note.append(line)
    return note


def check_neutrality(block: str) -> list[str]:
    """RF-3: each note lists the five forms under their exact labels, in order,
    keeps its neutrality sentence, and has no ranking word or selection mark."""
    errors: list[str] = []
    for index, heading in enumerate(NOTE_HEADINGS):
        where = f"RF-3 {CANONICAL}: {heading}"
        lines = note_lines(block, heading)
        if lines is None:
            errors.append(f"RF-3 {CANONICAL}: note text heading {heading} is missing")
            continue
        for line in lines:
            if not line.startswith(">"):
                errors.append(f"{where} has a line outside the quoted note text: {line[:60]!r}")
        if NEUTRALITY[index] not in lines:
            errors.append(f"{where} lacks its neutrality sentence verbatim")
        items = [line for line in lines if LIST_ITEM.match(line)]
        labels = [names[index] for names in OPTIONS]
        if len(items) != len(labels):
            errors.append(f"{where} lists {len(items)} options, expected {len(labels)}")
        else:
            for line, label in zip(items, labels):
                if not line.startswith(f"> - {label}"):
                    errors.append(f"{where} option out of order or relabelled: "
                                  f"expected it to open with {label!r}, found {line[:60]!r}")
        for line in lines:
            if line == NEUTRALITY[index]:
                continue
            for pattern, kind in ((RANKING_WORDS, "ranking word"), (SELECTION_MARK, "selection mark")):
                match = pattern.search(line)
                if match:
                    errors.append(f"{where} carries the {kind} {match.group(0)!r} in {line[:60]!r}")
    return errors


def _resolve(path: Path, root: Path) -> Path:
    """Resolve `path` against the invocation root, then this script's own
    skill folder (PORT-MODE fallback for dist-root invocations)."""
    candidate = root / path
    if candidate.is_file():
        return candidate
    return Path(__file__).resolve().parent.parent / path


def check(root: Path) -> tuple[list[str], list[str]]:
    """Run RF-1 to RF-3 under `root`; a missing file exits 2. Returns the
    errors and the list of surfaces whose body block was relocated."""
    canonical = _resolve(CANONICAL, root)
    if not canonical.is_file():
        print(f"ERROR: required file missing: {CANONICAL}", file=sys.stderr)
        raise SystemExit(2)
    block, errors = extract_marker_block(canonical.read_bytes().decode("utf-8"),
                                         f"RF-1 {CANONICAL}", BEGIN, END, "review-form note")
    relocated: list[str] = []
    if block is not None:
        errors += check_neutrality(block)
    for rel in SURFACES:
        surface = _resolve(rel, root)
        if not surface.is_file():
            print(f"ERROR: required file missing: {rel}", file=sys.stderr)
            raise SystemExit(2)
        text = surface.read_bytes().decode("utf-8")
        if BEGIN not in text and END not in text:
            # PORT-MODE: the surface body holds no marker pair at all — the
            # note block was relocated to the canonical file, so there is
            # nothing to byte-compare here.
            relocated.append(str(rel))
            continue
        copy, copy_errors = extract_marker_block(text, f"RF-2 {rel}", BEGIN, END, "review-form note")
        errors += copy_errors
        if copy is not None and block is not None and copy != block:
            errors.append(f"RF-2 {rel}: review-form note block differs from {CANONICAL} "
                          f"({first_difference(copy, block)})")
    return errors, relocated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    errors, relocated = check(args.root)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    if relocated:
        print(f"{PORT_MODE_MSG} ({CANONICAL}; inline copy absent from: "
              f"{', '.join(relocated)})")
    else:
        print(f"check_review_form_note_sync: OK ({len(SURFACES)} surfaces match {CANONICAL})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''


def apply_sync_port(dist: Path, dry: bool) -> int:
    """Write the PORT-MODE version of scripts/check_review_form_note_sync.py
    into all five skill folders.

    tools/build_antigravity.py regenerates the bundled scripts from upstream on
    every build, which wipes this patch — so the extractor applies it itself
    instead of requiring it as a precondition. Idempotent: a copy that already
    carries "PORT-MODE" (or is byte-identical to the patch) is left untouched,
    and the written bytes are the constant above, so the md5 is
    build-independent.
    """
    if hashlib.md5(PORTED_SYNC_SCRIPT.encode("utf-8")).hexdigest() != PORTED_SYNC_SCRIPT_MD5:
        raise SystemExit("PORTED_SYNC_SCRIPT constant drifted from its recorded md5")
    patched = 0
    for skill in SKILLS:
        script = dist / skill / "scripts" / "check_review_form_note_sync.py"
        if script.is_file():
            current = script.read_text(encoding="utf-8")
            if current == PORTED_SYNC_SCRIPT or "PORT-MODE" in current:
                continue
        if not dry:
            script.parent.mkdir(parents=True, exist_ok=True)
            script.write_text(PORTED_SYNC_SCRIPT, encoding="utf-8")
        patched += 1
    return patched


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dist", type=Path, default=REPO / "antigravity")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    dist = args.dist

    # The PORT-MODE sync-script patch is applied here (not preconditioned):
    # a fresh build regenerates the scripts from upstream, wiping it.
    n_ported = apply_sync_port(dist, args.dry_run)
    print(f"PORT-MODE sync-script patch: {n_ported} copy(ies) written "
          f"(deterministic md5 {PORTED_SYNC_SCRIPT_MD5})")

    by_skill: dict[str, list[dict]] = {}
    for op in OPS:
        by_skill.setdefault(op["skill"], []).append(op)

    changed: dict[str, list[str]] = {}
    print("== Progressive-disclosure extraction (audit/2-prompt-auditor.md §1.3) ==\n")
    for skill in SKILLS:
        ops = by_skill.get(skill, [])
        if not ops:
            continue
        print(f"[{skill}]")
        for op in ops:
            res = apply_op(op, dist, args.dry_run)
            print(f"  {res['status']:16} {res['id']}"
                  + (f"  (moved {res['moved_words']} words)" if res.get("moved_words") else ""))
            if res["status"].startswith("ERROR"):
                return 1
            if res["status"] == "applied" and res.get("before") is not None:
                print(f"                   body words: {res['before']} -> {res['after']}")
            # Deterministic bookkeeping regardless of applied/already-applied.
            changed[f"{skill}/SKILL.md"] = sorted(
                {p for o in ops for p in o["patches"]})
            if op["target"]:
                changed.setdefault(f"{skill}/{op['target']}", []).extend(op["patches"])
        print()
    # The review-form-note sync scripts are patched files too (PD3/PD9).
    for skill in SKILLS:
        changed[f"{skill}/scripts/check_review_form_note_sync.py"] = ["PD3", "PD9"]

    n_ids = update_manifest(dist, changed, args.dry_run)
    print(f"manifest.patches.json: {len(changed)} file record(s) ensured, "
          f"{n_ids} new patch id(s){' (dry-run)' if args.dry_run else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
