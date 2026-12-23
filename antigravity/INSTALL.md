# Install — Google Antigravity (App · IDE · CLI)

*Install guide for the Antigravity Edition of Academic Research Skills.*

## 1. Requirements

- **Google Antigravity** (App, IDE or CLI) — installed and signed in to your account.
- Skill files are in this package: 5 folders (`academic-paper`, `academic-paper-reviewer`,
  `academic-pipeline`, `deep-research`, `sr-screener`) + `install.sh`.
- *Optional* (for some features): `python3` (validation scripts),
  `pandoc` (DOCX output), `tectonic` (PDF output). None are required —
  the core flow works without Python and degrades gracefully when tools are missing.

## 2. Install

### A) With the installer (recommended)

```bash
cd /full/path/to/package            # this package's directory
chmod +x install.sh
./install.sh --global             # all projects
# or
cd /your/project/root
/full/path/to/package/install.sh --workspace # current project only
# single skill:
/full/path/to/package/install.sh --global --only deep-research,sr-screener
```

- **Global scope**: `~/.gemini/config/skills/<skill>/` — visible in every project across the Antigravity App, IDE and CLI.
- **Workspace scope**: `<project>/.agents/skills/<skill>/` — for that project only; can be committed to version control.

### B) Manual

Copy the 5 skill folders into the target directory:

```bash
mkdir -p ~/.gemini/config/skills
cp -R deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener \
      ~/.gemini/config/skills/
```

> **Note:** Skill folders are self-contained — you do not need to copy an extra
> `shared/` or scripts folder. Antigravity loads one folder per skill;
> all resource paths resolve within the package relative to SKILL.md.

## 3. Verify

1. **Antigravity CLI**: open a new session → type `/skills` → the 5 skills should be listed:
   `academic-paper`, `academic-paper-reviewer`, `academic-pipeline`, `deep-research`, `sr-screener`.
2. **Antigravity App**: ask "What skills are available?".
3. **Smoke test**:
   - `Do a quick research brief on retrieval-augmented generation` → triggers `deep-research` (quick mode).
   - `Review my paper` (+ some text) → triggers `academic-paper-reviewer`.

## 4. Troubleshooting

| Symptom | Fix |
|---|---|
| Not listed under `/skills` | Make sure the folder sits **directly** under the skills directory: `<skills>/<skill>/SKILL.md`. A nested folder (`<skills>/<package>/<skill>`) does not work. |
| Skill does not trigger | Name the skill explicitly: `/deep-research …` or "use the deep-research skill …". |
| Script errors | Verify Python 3 (3.10+) exists with `python3 --version`. See below for required packages. |
| No DOCX/PDF output | Install `pandoc` / `tectonic`; when absent the skill produces Markdown and gives conversion instructions (upstream behavior). |

**Python dependencies (for optional features):**

```bash
python3 -m pip install pyyaml jsonschema ruamel-yaml openpyxl pypdf defusedxml
# Verify:
python3 -c "import yaml, jsonschema, ruamel.yaml, openpyxl, pypdf, defusedxml; print('OK')"
```

> **Note:** Without the dependencies the skills' core flow keeps working;
> only some validation scripts degrade. Scripts that detect a missing package
> usually print `Missing dependency: … pip install …`.

**Extracting from the zip:**

```bash
unzip academic-research-skills-antigravity-v1.4.0.zip -d ars && cd ars
```

> **Workspace scope warning:** `/full/path/to/package/install.sh --workspace`
> installs the skills under `.agents/skills/` **in the directory you are currently in** (pwd-dependent).
> Run it from **your project root**, not from the folder where the package was extracted.

## 5. Uninstall

Delete the relevant skill folders:

```bash
rm -rf ~/.gemini/config/skills/{academic-paper,academic-paper-reviewer,academic-pipeline,deep-research,sr-screener}
```

On update, old folders are kept under `.academicgravity-backup.XXXXXX` one level above the target. To revert, close the session and swap the new folders with the backup ones.
