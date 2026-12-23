# AcademicGravity

**English** · [Türkçe](README.tr.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Italiano](README.it.md)

**Five skills for academic research in Google Antigravity**

Start with a research question, a set of records or a draft. Choose one task or follow the manuscript through revision with checkpoints at each stage.

[**v1.4.0**](https://github.com/yonetici/AcademicGravity/releases/tag/v1.4.0) · [Verification](audit/release-v14.md) · [Live Quickcheck](tools/evals/LIVE-QUICKCHECK.md) · [Examples](antigravity/EXAMPLES-PROMPTS.md) · [Changes](antigravity/CHANGELOG-port.md) · [Contribute](CONTRIBUTING.md)

| Skill|When to use it |
|---|---|
| `deep-research` | Compare evidence, check claims and plan a systematic review. |
| `sr-screener` | Screen records against eligibility criteria and document exclusions. |
| `academic-paper` | Outline a paper, check citations or draft a response to reviewers. |
| `academic-paper-reviewer` | Simulate peer review and check whether revisions address each concern. |
| `academic-pipeline` | Coordinate research, writing, review and revision. |

## Why AcademicGravity vs upstream

| Capability | Upstream (`academic-research-skills`) | AcademicGravity (v1.4.0) |
|---|---|---|
| Platform packaging | Claude Code plugin layout | 5 self-contained Antigravity skills + strict `agy plugin validate` |
| Safety hooks | Claude Code hooks | Antigravity `SessionStart` notice + `PreToolUse` write-scope guard |
| Entry-file token load | ~30k words across 5 `SKILL.md` files | ~13k words via progressive disclosure (all 5 under 24 KB / 5k words) |
| Methodology & consent | Upstream baseline | Literature-backed ROBINS-I, REML/HK, GRADE, zero-cell + GDPR/KVKK consent gates |
| Multilingual triggers | Primarily English | Native Turkish triggers + 5 localized READMEs + negative disambiguation triggers |
| Release verification | Upstream pytest suite | 172 automated packaging checks + 58-prompt static routing + SHA-256 checksums |

## Install one package

Download and extract one ZIP. The plugin includes a session announcement and a write guard. For a single project, use the standalone skills instead. Run the plugin commands from the directory containing the extracted folder.

### [Plugin · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.4.0/academic-research-skills-plugin-v1.4.0.zip)

```bash
agy plugin validate --strict ./academic-research-skills
agy plugin install ./academic-research-skills
```

### [Standalone skills · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.4.0/academic-research-skills-antigravity-v1.4.0.zip)

From your project root, replace the example path with the actual installer path. Use `--global` for all projects.

```bash
bash /path/to/academicgravity/install.sh --workspace
```

## Try it

Open a new session and check `/skills`. Try this with a fictional topic.

> Use academic-paper to plan a literature review chapter on how students take notes. Ask which sources I have before drafting.

Expect a question about sources. If another skill activates, name the skill and mode explicitly.

## What was tested

The package passed 172 checks before and after extraction and strict CLI validation. The 58 static prompts cover 35 modes. Live model accuracy remains unmeasured.

Check every citation. Simulated reviewers cannot replace independent human review. Obtain permission before sharing confidential manuscripts. The write guard can allow operations on parsing errors.

## Build from source

In a clone, use Python 3.13, Git, Bash, zip, unzip and the Antigravity CLI.

```bash
git submodule update --init
python3.13 -m venv .venv313
.venv313/bin/python -m pip install -r requirements.txt
REQUIRE_AGY=1 tools/run_all_tests.sh
```

## License and attribution

Adapted from Cheng-I Wu’s [academic-research-skills](https://github.com/Imbad0202/academic-research-skills). Attribution required. Noncommercial use only. [CC BY-NC 4.0](LICENSE) · [NOTICE](NOTICE.md)
