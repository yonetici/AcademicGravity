#!/usr/bin/env bash
# ars_guard.sh — Academic Research Skills (Antigravity Edition) write-scope guard.
#
# Antigravity PreToolUse lifecycle hook — the port of upstream hooks/run_guard.sh
# (Claude Code) to the Antigravity hook contract (audit/3-platform-specialist.md §5).
#
# CONTRACT (docs/hooks "Lifecycle hooks"):
#   stdin  : one event JSON object, e.g.
#            {"toolCall":{"name":"write_file","args":{"Path":"/abs/path"}}}
#            {"toolCall":{"name":"edit_file","args":{"Path":"/abs/path"}}}
#            {"toolCall":{"name":"run_command","args":{"CommandLine":"..."}}}
#   stdout : exactly ONE JSON decision object:
#            {"decision":"allow"}                       -> continue normally
#            {"decision":"deny","reason":"..."}         -> server-side hard block
#            {"decision":"ask","reason":"..."}          -> ask the user for approval
#   exit   : ALWAYS 0. A non-zero exit is treated by Antigravity as "hook
#            execution error" and silently ignored (fail-open), so we never
#            exit non-zero — we emit a valid decision instead.
#
# POSTURE (upstream run_guard.sh philosophy — graceful degradation):
#   The guard is OPTIONAL hardening; ARS core needs no Python and no hooks.
#   If no JSON parser is available (no python3, no jq), or the event cannot be
#   parsed, the guard degrades to a PASS-THROUGH decision and exits 0. It never
#   locks the user out of writes because of an environment gap in the guard
#   itself. Deny is reserved for the narrow case the guard exists for: writes
#   into ARS skill folders (installed or in-repo), which are read-only assets.
#
# Parser fallback chain: python3 (PATH; probed, so Windows Store stubs fail the
# probe cleanly) -> jq -> PASS-THROUGH. /usr/bin/python3 is deliberately NOT
# hard-coded (not portable across macOS/Homebrew/Linux/Windows-Git-Bash).
#
# The guard's own location (its directory, resolved from $0) is EXEMPT from the
# guard, so installing/updating these hook files themselves is never blocked.
#
# Bash 3.2 compatible; no non-POSIX constructs beyond grep -E/-q.

# --- decision helpers (each ends the script) ---------------------------------
_allow() { printf '{"decision":"allow"}\n'; exit 0; }

_DENY_REASON='ARS guard / ARS korumasi: skill klasorleri salt-okunurdur (read-only). Bu yola yazmak yerine degisikligi paket disinda yapin; guncelleme icin paketi yeniden kurun. / Skill folders are read-only assets; write outside the skills directories, or reinstall the package to update it.'
_ASK_REASON='ARS guard / ARS korumasi: komut bir skill klasorune yaziyor gorunuyor; onay gerektirir. / This command appears to write into an ARS skill folder and needs explicit confirmation.'

_deny()  { printf '{"decision":"deny","reason":"%s"}\n' "$_DENY_REASON"; exit 0; }
_ask()   { printf '{"decision":"ask","reason":"%s"}\n' "$_ASK_REASON"; exit 0; }

# --- inputs -------------------------------------------------------------------
input="$(cat 2>/dev/null || true)"
[ -n "$input" ] || _allow

# --- protected locations ------------------------------------------------------
# The five ARS skill folders, wherever they are installed:
#   ~/.gemini/config/skills/<name>            (global install)
#   <project>/.agents/skills/<name>           (workspace install)
#   .../plugin-build/.../skills/<name>        (plugin layout)
# and the in-repo distribution: <repo>/antigravity/<name>  (any "antigravity/"
# path segment followed by a skill name).
_SKILL_ALT='academic-paper|academic-paper-reviewer|academic-pipeline|deep-research|sr-screener'
_PROTECTED_RE="(^|/)skills/(${_SKILL_ALT})(/|\$)|/antigravity/(${_SKILL_ALT})(/|\$)"
_SKILLS_DIR_RE='(^|/)skills(/|$)'

# --- parser fallback chain ----------------------------------------------------
PYBIN=""
if command -v python3 >/dev/null 2>&1; then
    # Probe, don't trust: Windows "python3" can be a 0-byte Store stub that
    # exists on PATH but cannot import anything (upstream issue #454 pattern).
    if python3 -c 'import json,sys' >/dev/null 2>&1; then
        PYBIN="python3"
    fi
fi
if [ -z "$PYBIN" ] && command -v jq >/dev/null 2>&1; then
    if printf '{}' | jq -e . >/dev/null 2>&1; then
        JQBIN="jq"
    fi
fi

if [ -n "$PYBIN" ]; then
    _py_field() {
        # $1 = dotted Python lookup chain (already safety-reviewed literals)
        printf '%s' "$input" | "$PYBIN" -c '
import json, sys
try:
    d = json.load(sys.stdin)
except Exception:
    print("")
    sys.exit(0)
tc = d.get("toolCall") or {}
args = tc.get("args") or ""
if not isinstance(args, dict):
    args = {}
key = sys.argv[1]
val = tc.get(key) if key == "name" else args.get(key)
print(val if isinstance(val, str) else "")
' "$1" 2>/dev/null || printf ''
    }
    name="$(_py_field name)"
    fpath="$(_py_field Path)"
    cmd="$(_py_field CommandLine)"
elif [ -n "$JQBIN" ]; then
    name="$(printf '%s' "$input" | "$JQBIN" -r '.toolCall.name // empty' 2>/dev/null || printf '')"
    fpath="$(printf '%s' "$input" | "$JQBIN" -r '.toolCall.args.Path // empty' 2>/dev/null || printf '')"
    cmd="$(printf '%s' "$input" | "$JQBIN" -r '.toolCall.args.CommandLine // empty' 2>/dev/null || printf '')"
else
    # No parser available: fail-open pass-through (never block, never exit != 0).
    _allow
fi

# Unparseable/empty event -> pass-through.
[ -n "$name" ] || _allow

# --- the guard's own location is exempt ---------------------------------------
_guard_dir="$(cd "$(dirname "$0")" 2>/dev/null && pwd || printf '')"
if [ -n "$_guard_dir" ]; then
    case "$fpath" in "$_guard_dir"/*) _allow ;; esac
    case "$cmd"   in "$_guard_dir"/*) _allow ;; esac
fi
case "$fpath" in "$0") _allow ;; esac

# --- classifiers ---------------------------------------------------------------
is_protected() {  # $1 = path or command line; true if it targets a skill folder
    printf '%s' "$1" | grep -Eq "$_PROTECTED_RE"
}
mentions_skills_dir() {  # $1 = command line; true if it touches any skills/ dir
    printf '%s' "$1" | grep -Eq "$_SKILLS_DIR_RE"
}
looks_like_write() {  # $1 = command line; heuristic write detection (advisory)
    _c="$1"
    case "$_c" in
        *'>>'*) return 0 ;;
    esac
    case "$_c" in
        *'2>'*|*'&>'*|*'>&'*) : ;;   # stderr/stdout redirects are not file writes
        *'>'*) return 0 ;;
    esac
    case "$_c" in
        *sed*) case "$_c" in *'-i'*) return 0 ;; esac ;;
    esac
    case "$_c" in
        # git only counts when paired with a mutating subcommand
        *git\ add*|*git\ commit*|*git\ clean*|*git\ checkout*|*git\ restore*|*git\ reset*|*git\ rm*|*git\ mv*|*git\ apply*|*git\ stash*) return 0 ;;
    esac
    printf '%s' "$_c" | grep -Eq '(^|[;&|[:space:]])(rm|rmdir|mv|cp|ln|mkdir|touch|truncate|chmod|chown|dd|tee|install|rsync|shred)([[:space:]]|$)' \
        && return 0
    return 1
}

# --- decision ------------------------------------------------------------------
case "$name" in
    write_file|edit_file)
        [ -n "$fpath" ] || _allow
        is_protected "$fpath" && _deny
        _allow
        ;;
    run_command)
        [ -n "$cmd" ] || _allow
        if is_protected "$cmd" || mentions_skills_dir "$cmd"; then
            looks_like_write "$cmd" && _ask
        fi
        _allow
        ;;
    *)
        # Any other tool: pass through explicitly (Antigravity accepts "allow").
        _allow
        ;;
esac

# Unreachable safety net: whatever happens above, fail open.
_allow
