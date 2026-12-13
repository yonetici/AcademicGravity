# Contributing

Thanks for your interest in improving **AcademicGravity** — five self-contained
Antigravity skills for academic research.

## Repository layout

| Path | What it is |
|---|---|
| `antigravity/` | The delivered distribution: 5 skill folders + docs + hooks + manifests |
| `tools/` | Build, validation, extraction, packaging and evals tooling |
| `audit/` | Independent audit reports (evidence-backed findings) |
| `upstream/` | NOT included — you clone it yourself (see below) |

## Development setup

```bash
# 1. Clone this repo
git clone https://github.com/yonetici/AcademicGravity.git
cd AcademicGravity

# 2. Clone the upstream reference (required by build/validate tools; never modified)
git clone https://github.com/Imbad0202/academic-research-skills.git upstream

# 3. Python env for the tooling
python3 -m venv .venv313
.venv313/bin/pip install pyyaml jsonschema ruamel-yaml openpyxl pypdf defusedxml pytest
```

## The one rule that matters

**Never hand-edit files under `antigravity/<skill>/`.** The build regenerates them.
All content changes flow through the pipeline:

- **Prompt fixes** → add exact old/new strings + justification to `CONTENT_PATCHES[]`
  in `tools/build_antigravity.py` (literature-backed corrections live here).
- **Body slimming (token savings)** → extend `OPS[]` in `tools/extract_modes.py`
  (heading-located, byte-preserving moves to `references/`).
- **Frontmatter** (name/description/metadata) → `DESCRIPTION_REWRITES` in the builder.

Then run the full pipeline — it must stay green:

```bash
tools/run_all_tests.sh          # build → extract → 172 checks → lint → evals → plugin → zip round-trip
```

Every divergence from upstream is recorded automatically in
`antigravity/manifest.patches.json` and must be described in
`antigravity/PORT_PATCHES.md` + `antigravity/CHANGELOG-port.md`.
Bump `tools/version.env` for a release; `tools/check_release.py` guards consistency.

## Pull requests

1. One logical change per PR; include the pipeline output in the description.
2. New behaviour ⇒ a new validator check in `tools/validate_package.py`.
3. Findings need evidence (file:line or command output), not opinions.

## License / attribution

Upstream work: © Cheng-I Wu and contributors, **CC-BY-NC-4.0**. This port keeps the
same license and attribution (`LICENSE`, `NOTICE.md`). Non-commercial use only;
commercial reuse requires the upstream author's permission.
