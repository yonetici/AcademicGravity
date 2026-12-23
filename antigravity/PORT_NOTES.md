# Port Notes — Claude Code → Google Antigravity (v1.4.0, patched variant; upstream v3.24.7)

*Technical notes on how this Antigravity distribution was produced and what
differs from the upstream Claude Code plugin. Full list of deliberate deviations:
`PORT_PATCHES.md` + `manifest.patches.json`; version history: `CHANGELOG-port.md`.*

## Source

- Upstream: <https://github.com/Imbad0202/academic-research-skills> — commit record
  in `manifest.json` (full SHA).
- Upstream version: **3.24.7** (5 skills, 35 modes).
- License: **CC-BY-NC-4.0** — © Cheng-I Wu and contributors.
  Turkish routing, consent checks and methodology corrections are documented in PORT_PATCHES.md.

## Packaging model

Antigravity implements the Agent Skills standard: each skill is loaded **per folder**
and resource paths inside `SKILL.md` resolve **relative to the skill folder**.
Upstream, by contrast, is plugin-shaped: the 5 skill folders sit at the repo root
and use root-level `scripts/`, `shared/`, `agents/` resources.

Therefore every skill folder was made **self-contained**:
`tools/build_antigravity.py` computes the **transitive closure** of every file
reference appearing in a skill's texts and copies it into the skill folder under
the same sub-path layout:

- the skill's own content (`SKILL.md`, `agents/`, `references/`, `templates/`,
  `examples/`, `scripts/`) is kept as-is;
- root resources (`scripts/…`, `shared/…`, root `agents/…`) are copied in the
  required slice under `<skill>/scripts/…`, `<skill>/shared/…`, `<skill>/agents/…`;
- cross-skill references (such as `deep-research` → `academic-paper/references/…`)
  are embedded under `<skill>/academic-paper/references/…`;
- `MODE_REGISTRY.md` is included in every skill;
- `docs/**` background documents are packaged as leaves (the closure does not
  expand their references — they are historical design documents);
- registries (`shared/contracts/capability/stage_capability_matrix.json`,
  `degradation_registry.json`) are part of the closure too — the validation
  scripts they point at enter the package.

Result: put any single skill folder alone into a skills directory and it works.
`manifest.json` lists which upstream file was packaged into which skill.

## What changed

The five SKILL.md entries carry source information, the multilingual description, authority boundaries and routing. Workflow details live in the same folder's references directory. The patch record is kept in manifest.patches.json.

## What was ported vs. degraded

| Upstream feature | Antigravity counterpart |
|---|---|
| 5 skills, 35 modes | ✅ As-is; trigger phrases + `/skill-name` slash invocation |
| Agent cards (`agents/*.md`) | ✅ In the package; model files read them and apply the roles |
| Contract-audit scripts (`check_*.py`) | ✅ In the package; run when `python3` is available |
| Optional outputs (DOCX via Pandoc, PDF via Tectonic) | ✅ When the tool is installed; otherwise Markdown + instructions |
| Claude Code slash commands (`/ars-abstract` etc.) | ♻️ Command files were not translated to the Antigravity format; each command is served through the skill's trigger phrases and mode names (e.g. "write the abstract in abstract-only mode") |
| `hooks/` — PreToolUse write-scope guard | The add-on ships two optional hooks. In a standalone skill install follow hooks/INSTALL-HOOKS.md. Parse failures never block an action. |
| `${CLAUDE_PLUGIN_ROOT}` resource resolution | ⚠️ Not needed in Antigravity; all paths resolve relative to the skill folder |
| Cross-model verification transports (Codex/Gemini verifier CLIs) | ⚠️ Scripts run when the respective CLIs are installed on the machine; the step is skipped otherwise |

## Reproducing the build

Run from the source repository with Python 3.13. The ZIP distribution does not include the build tooling.

```bash
git submodule update --init
python3 -m pip install -r requirements.txt
REQUIRE_AGY=1 ./tools/run_all_tests.sh
```

The CLI test inspects the extracted plugin's structure. For live sessions follow tools/evals/RUNBOOK.md.
