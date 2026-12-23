# Academic Research Skills — Antigravity Edition

> Before uploading a confidential peer-review file, verify the journal's AI consent and data-processing terms. Use synthetic text on your first attempt.

**Google Antigravity skill package for academic research, writing, peer review and pipeline orchestration.**

> This is a self-contained Antigravity port of [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) v3.24.7
> (originally a Claude Code plugin), shipped as 5 self-contained skills.
> The original work belongs to Cheng-I Wu; this distribution is published under the
> **CC-BY-NC-4.0** license with attribution preserved.
>
> Upstream author: Cheng-I Wu. Distributed under CC-BY-NC-4.0 with attribution.
> **Port v1.4.0 (patched variant)** — distribution with slimmed entry files.
> Change list: `CHANGELOG-port.md` · deviations from upstream: `PORT_PATCHES.md`.

---

## Contents

| Skill | Version | What it does |
|---|---|---|
| `deep-research` | v2.12.1 | 13-agent deep-research team — 8 modes (full research, quick brief, literature review, fact-check, systematic review + meta-analysis, Socratic guidance…) |
| `academic-paper` | v3.3.1 | 12-agent academic writing line — 11 modes (draft, plan, outline, revision, abstract, citation check, LaTeX/DOCX/PDF output…) |
| `academic-paper-reviewer` | v1.11.1 | Role-separated 5-person review panel (Journal-Fit + 3 reviewers + Devil's Advocate) — 6 modes |
| `academic-pipeline` | v3.24.7 | Research → writing → integrity check → review → revision → final: a 10-stage orchestrator |
| `sr-screener` | v1.0.0 | Protocol-driven screening (title/abstract/full-text), double-blind review + adjudication, PRISMA 2020, RIS/PubMed/WoS/CSV reading |

Total: **5 skills · 35 modes · 40+ prompt roles (agent cards)**.

## Feature matrix

- ✅ **35 modes** — all registered in `MODE_REGISTRY.md`; packaged into every skill folder.
- ✅ **Agent cards** (`agents/*.md`) — every skill ships with its own agents.
- ✅ **Turkish triggers** — TR triggers + a negative trigger ("Don't use for …") in all 5 descriptions — supports correct selection.
- ✅ **References, templates, examples** (`references/`, `templates/`, `examples/`) — in the package.
- ✅ **Contract-audited validation scripts** (`scripts/check_*.py`) — in the package; run when Python 3 is present, degrade gracefully otherwise.
- ✅ **IPI evaluation fixtures** — the indirect prompt-injection probe runs from within the package.
- ✅ **Antigravity hooks add-on** (`hooks/`) — write-scope guard + session announcement (optional; `hooks/INSTALL-HOOKS.md`).
- ✅ **Plugin wrapper** — `tools/build_plugin.py` → `agy plugin install`-compatible package.
- ✅ **Progressive disclosure** — mode protocols live under `references/`; SKILL.md bodies slimmed (token savings).
- ✅ **Shared contracts + cross-skill references** — e.g. `deep-research` → `academic-paper/references/writing_quality_check.md` resolves within the package.
- ⚠️ **Optional runtime**: `python3` (scripts), `pandoc` (DOCX), `tectonic` (PDF). The core flow produces Markdown.
- ℹ️ **Claude Code-specific** `/ars-*` slash commands are inactive in Antigravity — use mode names (see `PORT_PATCHES.md` §B).

## FAQ

- **Which Antigravity surfaces?** App, IDE and CLI — all three. Global install: `~/.gemini/config/skills`; project install: `<project>/.agents/skills`.
- **Which model?** Any current Gemini model; the skills are prompt-driven and contain no model-specific pins (upstream's Claude model pins are inactive in this package).
- **Cost?** When a skill triggers, only the SKILL.md body + requested files are loaded (progressive disclosure). Bodies are slimmer in this release; `MODE_REGISTRY.md` + `references/` are read on demand.
- **Update?** Run the installer again with the same scope. Old folders are backed up. Version history: `CHANGELOG-port.md`.
- **Windows?** The skills are platform-independent; Python 3.10+ suffices for the optional Python scripts (6 helper scripts requiring bash do not run on Windows — this does not affect the core flow).
- **Does it work in other languages?** Yes — the descriptions carry Turkish triggers; if it does not auto-trigger, say `/skill-name` or "Use the <skill> skill: …" (`EXAMPLES-PROMPTS.md`).
- **Skill not listed?** Make sure the folder sits directly under the skills directory (`<skills>/<skill>/SKILL.md`); nested `<skills>/<package>/<skill>` is not loaded. The seemingly nested `<skill>/<other-skill>/` folders are reference copies — they are NOT skills.

## Install

See `INSTALL.md`. TL;DR:

```bash
./install.sh --global     # ~/.gemini/config/skills  (all Antigravity surfaces)
```

Then verify inside Antigravity: `/skills` (CLI) or "What skills are available?" (App).

## Usage

Each skill engages automatically via trigger phrases (e.g. "deep research on X",
"write a paper on Y", "review my paper", "screen these papers against my criteria")
or can be invoked directly: `/deep-research`, `/academic-paper`,
`/academic-paper-reviewer`, `/academic-pipeline`, `/sr-screener`.

Examples:

- `Do a systematic literature review: remote work and productivity` → `deep-research` (systematic-review mode)
- `Evaluate this draft like a peer reviewer` → `academic-paper-reviewer`
- `Run the whole process from research to manuscript` → `academic-pipeline`
- `Screen these 500 records against my inclusion criteria` → `sr-screener`

## Tests

This package passes a **7-layer** suite (`tools/run_all_tests.sh`):

1. **Build** — patched variant, all reference closure resolved.
2. **Mode extraction** — `tools/extract_modes.py` (idempotent; progressive disclosure).
3. **Package validation** (`tools/validate_package.py`): **local checks** — frontmatter
   schema (including TR + negative triggers), reference closure, boundaries, Python compilation,
   IPI fixtures, MODE_REGISTRY, **parity via the patch manifest**, body
   budget, distribution integrity + **zip round-trip**.
4. **Upstream Agent Skills lint** — 5/5 skills ≤ 1024 code points.
5. **Trigger-set validation** — `tools/evals/` (static scope).
6. **Plugin wrapper** — `plugin.json` + hooks validated.
7. **Zip round-trip** — package → unpack → re-validate.

Live model behavior is not measured by these tests. When the CLI is installed, the plugin is additionally validated in strict mode.

## License

Original content: **CC-BY-NC-4.0** — © Cheng-I Wu and contributors.
Non-commercial use; attribution required. Details: `LICENSE` and `NOTICE.md` in the package root.
