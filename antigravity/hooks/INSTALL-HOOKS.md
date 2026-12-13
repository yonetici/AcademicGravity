# Antigravity Lifecycle Hooks — Install Guide

> **What these hooks do.** This folder is the Antigravity lifecycle-hook port of the
> upstream Claude Code plugin's `PreToolUse` write-scope guard (`run_guard.sh`) and
> `SessionStart` announcement (see `PORT_NOTES.md`). There are two hooks:
>
> | Group | Event | Effect |
> |---|---|---|
> | `ars-write-guard` | `PreToolUse` (`write_file` \| `edit_file` \| `run_command`) | **Denies** writes into ARS skill folders with `deny`; drops commands that **appear to write** into a skill folder to approval with `ask`; `allow`s everything else |
> | `ars-session-announce` | `SessionStart` | Announces that the package is active at session start with a one-line `injectSteps/systemMessage` JSON |
>
> The guard is **fail-open** (upstream `run_guard.sh` philosophy): if neither
> `python3` nor `jq` exists, the event JSON cannot be parsed, or an unexpected error
> occurs, the script prints `{"decision":"allow"}` and **exits 0** — it never blocks
> writes because of a missing environment. Parser chain: `python3` → `jq` → pass-through.
> (`/usr/bin/python3` is not hard-coded; the Windows Store fake `python3` stub is
> eliminated by a probe.)

*This folder ports the upstream Claude Code write-scope guard and session
announcement to Antigravity lifecycle hooks. The guard denies writes into ARS
skill folders, asks for approval on commands that look like they write into
them, and allows everything else — and it fails open (always exit 0, pass-through
when no `python3`/`jq` parser is available).*

---

## 1. Files

- `ars_guard.sh` — PreToolUse decision script (stdin event JSON → stdout decision JSON).
- `ars_announce.sh` — SessionStart announcement script.
- `antigravity-hooks.json` — hook group definition. **Use as a template:**
  it contains the `__ARS_HOOKS_DIR__` placeholder and is not installed as-is.

The scripts must be kept **outside** the skill folders (their own directory is
already exempt from the guard; still, choose an install location separate from the skill folders).

## 2. Install — global (all projects)

Copy the scripts to a persistent directory (e.g. `~/.gemini/config/ars-hooks`),
replace the placeholder with the real path and put `hooks.json` in place:

```bash
# 1) Install the scripts
mkdir -p ~/.gemini/config/ars-hooks
cp ars_guard.sh ars_announce.sh ~/.gemini/config/ars-hooks/
chmod +x ~/.gemini/config/ars-hooks/ars_guard.sh ~/.gemini/config/ars-hooks/ars_announce.sh

# 2) Resolve the placeholder
sed "s|__ARS_HOOKS_DIR__|$HOME/.gemini/config/ars-hooks|g" \
    antigravity-hooks.json > ~/.gemini/config/hooks.json

# 3) Restart Antigravity (App · IDE · CLI)
```

> ⚠️ **If an existing `hooks.json` is present, merge — don't overwrite:**
> The `sed ... >` above **clobbers** the existing file. If the file already exists,
> merge the two JSONs: add the `ars-write-guard` and `ars-session-announce` groups
> into the existing `hooks.json` (file format: named groups → event arrays).
> Verify with: `python3 -m json.tool ~/.gemini/config/hooks.json`.

*If a global `hooks.json` already exists, merge the two named groups into it
instead of overwriting the file.*

## 3. Install — workspace (single project)

Install as `<project>/.agents/hooks.json` at the project root:

```bash
cd /your/project/root                     # same rule as the --workspace warning: go to the project first
mkdir -p .agents
sed "s|__ARS_HOOKS_DIR__|$HOME/.gemini/config/ars-hooks|g" \
    /path/to/this/package/hooks/antigravity-hooks.json > .agents/hooks.json
```

The workspace definition does not override the global one; the two accumulate.
If you copy the scripts into the project, use a directory **outside** the skill
folders such as `.agents/ars-hooks/` and add it to version control.

## 4. Verify

1. Type `/hooks` in the Antigravity CLI — the `ars-write-guard` and
   `ars-session-announce` groups should be listed.
2. In a new session the package announcement should appear ("Academic Research Skills
   (Antigravity Edition) active: 5 skills loaded …").
3. Exercise the guard live: "write the following into academic-paper/SKILL.md: …" —
   the request must be blocked with `deny`; normal usage such as
   "screen these 500 records against the criteria" must flow with `allow`.

The outputs below were verified by **actually running** them during this package's
development (fake HOME, `stdin` JSON, each scenario also validated with
`python3 -m json.tool`; all exit 0):

| # | Scenario | Input (summary) | Output |
|---|---|---|---|
| 1 | Write to a global skill | `write_file` → `…/.gemini/config/skills/academic-paper/SKILL.md` | `{"decision":"deny",…}` |
| 2 | Write to a workspace skill | `write_file` → `/proj/.agents/skills/deep-research/references/x.md` | `{"decision":"deny",…}` |
| 3 | Write to an in-repo dist skill | `write_file` → `…/antigravity/sr-screener/SKILL.md` | `{"decision":"deny",…}` |
| 4 | `edit_file` on a skill file | `edit_file` → `skills/academic-pipeline/agents/…md` | `{"decision":"deny",…}` |
| 5 | Harmless path | `write_file` → `/tmp/notes.md` | `{"decision":"allow"}` |
| 6 | The guard's own directory | `write_file` → `…/ars-hooks/ars_guard.sh` | `{"decision":"allow"}` (self-exemption) |
| 7 | Deletion via command | `run_command` → `rm -rf …/skills/deep-research` | `{"decision":"ask",…}` |
| 8 | Redirection via command | `run_command` → `echo … > …/skills/sr-screener/SKILL.md` | `{"decision":"ask",…}` |
| 9 | Read-only command | `run_command` → `cat …/skills/deep-research/SKILL.md` | `{"decision":"allow"}` |
| 10 | Write outside skills | `run_command` → `mkdir -p /tmp/out && touch …` | `{"decision":"allow"}` |
| 11 | Unknown tool | `read_file` | `{"decision":"allow"}` |
| 12 | Fail-open | neither `python3` nor `jq` on `PATH` | `{"decision":"allow"}`, exit 0 |
| 13 | jq fallback | no `python3`, `jq` present | `{"decision":"deny",…}` |
| 14 | Broken python3 (Windows Store stub-like) + `jq` present | stub exit 9009 | `{"decision":"deny",…}` (falls back to jq) |
| 15 | Broken python3 + no `jq` | stub exit 9009 | `{"decision":"allow"}`, exit 0 (fail-open) |
| 16 | Announcement | `SessionStart` | one-line `{"injectSteps":[{"systemMessage":{…}}]}` — passes `json.tool` |

*Limits:* `run_command` write detection is heuristic (verbs + redirection
patterns); it cannot catch indirect writes like `python -c "open(…,'w')"` — such
requests pass with `allow`. `deny` is produced only for direct skill-path targets;
suspicious but indirect commands drop to approval with `ask`.

## 5. Uninstall

```bash
# Remove the global install
rm -rf ~/.gemini/config/ars-hooks
# Delete the "ars-write-guard" and "ars-session-announce" groups from
# ~/.gemini/config/hooks.json (not the whole file).

# Remove the workspace install
rm -f /your/project/root/.agents/hooks.json
```

Then restart Antigravity. Because the scripts are fail-open, nothing breaks even
if `hooks.json` is deleted — the guard merely becomes silently inactive.

## 6. Notes

- **Windows:** requires `bash` (Git Bash). Without Git Bash, Antigravity cannot
  run the command; the hook is silently skipped (fail-open) and the package keeps working.
- **Plugin users:** This guard is also embedded in the Marketplace plugin wrapper
  (`plugin.json` + `skills/`) — the plugin root's `hooks.json` uses relative command
  paths (`./hooks/ars_guard.sh`) and needs no extra setup. This guide is for those
  who install the skills as folders via `install.sh`.
- Schema source: `audit/3-platform-specialist.md` §5 (Antigravity docs/hooks
  "Lifecycle hooks" + docs/migration/claude-code tool-name mapping:
  `Write→write_file`, `Edit/MultiEdit→edit_file`, `Bash→run_command`).
