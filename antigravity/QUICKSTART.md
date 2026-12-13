# Quickstart (10 minutes)

> Before uploading a confidential peer-review file, verify the journal's AI consent and data-processing terms. Use synthetic text on your first attempt.

**Install in five steps; the sixth is troubleshooting.**
*Port v1.2.0 · upstream v3.24.5.*

---

**1) Unzip the archive** — Extract the downloaded zip into a folder.
At the root you should see `README.md`, `INSTALL.md` and `install.sh`; the 5 skill folders
(`academic-paper`, `academic-paper-reviewer`, `academic-pipeline`, `deep-research`,
`sr-screener`) sit next to them.

**2) Install with one command (recommended)** —
Open a terminal, change into the extracted folder and run:

```bash
chmod +x install.sh && ./install.sh --global
```

This installs the skills under `~/.gemini/config/skills/`; they become visible
in every project across the Antigravity App, IDE and CLI.

> ⚠️ **`--workspace` warning:** `--workspace` installs the skills into the
> **current directory** (`pwd`) — not the zip folder! If you want them in a single
> project, `cd /your/project/root` **first**, then run
> `/full/path/to/package/install.sh --workspace`.

**3) Restart Antigravity** — Quit and reopen the App, IDE or
CLI; newly installed skills may not be listed without a restart.

**4) Verify the install** — Type `/skills` in the CLI;
all 5 skills should be listed. In the App, ask: *"What skills are available?"*

**5) Get your first brief** — Type:
*"Do a quick research brief on retrieval-augmented generation"*
→ `deep-research` (quick mode, 500–1,500 words) kicks in.
If you want to try another language, anchor the skill by name: *"Use the deep-research skill:
prepare a quick research brief on X."* More examples:
`EXAMPLES-PROMPTS.md`.

**6) Troubleshooting** —

| Symptom | Where to go |
|---|---|
| Skill not listed | Check the install target: `ls ~/.gemini/config/skills/` — details in `INSTALL.md` §4 |
| Doesn't trigger | Name the skill explicitly: `/deep-research` or "Use the deep-research skill: …" |
| Script errors | `python3 --version` → must be 3.10+; if missing, optional layers degrade silently (the core flow runs without Python) |
| Want to uninstall | `INSTALL.md` §5 (global: `~/.gemini/config/skills/`, workspace: `<project>/.agents/skills/`) |
| Write guard | Optional hooks: `hooks/INSTALL-HOOKS.md` |

---

See `README.md` for what the package does, `INSTALL.md` for install details and `PORT_NOTES.md` for version/port notes.
