#!/usr/bin/env bash
# run_all_tests.sh — end-to-end test round for the Antigravity distribution.
#
# Layers:
#   1) Rebuild (tools/build_antigravity.py, patched variant)
#   2) Package validation (tools/validate_package.py) — frontmatter, closure,
#      parity (via the patch manifest), IPI fixtures, body budget
#   3) Upstream Agent Skills lint (description <= 1024)
#   4) Trigger-set validation (tools/evals/routing_conflicts.py --validate-only)
#   5) Zip packaging + unpack round + re-validation of the unpacked copy
#
# Note: the upstream pytest suite (pytest scripts/ tests/) is a separate, longer
# round; this script does not cover it. Optional flag:
#   --with-upstream-pytest   also run the upstream suite (PATH set up)
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# Python resolution: $PYTHON wins; otherwise prefer the repo-local .venv313,
# then the parent checkout's .venv313, then bare python3.
if [ -n "${PYTHON:-}" ]; then
  PY="$PYTHON"
elif [ -x "$ROOT/.venv313/bin/python" ]; then
  PY="$ROOT/.venv313/bin/python"
elif [ -x "$ROOT/../.venv313/bin/python" ]; then
  PY="$ROOT/../.venv313/bin/python"
else
  PY=python3
fi
[ -x "$PY" ] || PY=python3

# single version source (tools/version.env)
PORT_VERSION="$(grep -E '^PORT_VERSION=' "$ROOT/tools/version.env" | cut -d= -f2)"

pin="$(sed -n 's/^UPSTREAM_COMMIT=//p' "$ROOT/tools/version.env")"
[[ "$(git -C "$ROOT/upstream" rev-parse HEAD)" == "$pin" ]] || { echo "Unexpected upstream revision"; exit 1; }
[[ -z "$(git -C "$ROOT/upstream" status --porcelain)" ]] || { echo "Dirty upstream"; exit 1; }
grep -Fq "## [$PORT_VERSION]" "$ROOT/antigravity/CHANGELOG-port.md" || { echo "Missing changelog entry"; exit 1; }
grep -Fq "Port v$PORT_VERSION " "$ROOT/antigravity/README.md" || { echo "Stale README"; exit 1; }
echo "== [1/7] Rebuild (patched variant) =="
"$PY" "$ROOT/tools/build_antigravity.py"

echo "== [2/7] Mode extraction (progressive disclosure) =="
"$PY" "$ROOT/tools/extract_modes.py"

"$PY" "$ROOT/tools/compact.py"
"$PY" "$ROOT/tools/test_method_patches.py" "$ROOT/antigravity"
echo "== [3/7] Package validation =="
"$PY" "$ROOT/tools/validate_package.py"

echo "== [4/7] Upstream description lint =="
"$PY" "$ROOT/upstream/scripts/check_skill_description_length.py" --repo-root "$ROOT/antigravity"

echo "== [5/7] Trigger-set validation (evals) =="
"$PY" "$ROOT/tools/evals/routing_conflicts.py" --validate-only

echo "== [6/7] Plugin wrapper =="
"$PY" "$ROOT/tools/build_plugin.py"

"$PY" "$ROOT/tools/check_release.py"
echo "== [7/7] Zip + round-trip =="
ZIP="$ROOT/academic-research-skills-antigravity-v$PORT_VERSION.zip"
rm -f "$ZIP"
( cd "$ROOT/antigravity" && zip -qr "$ZIP" . -x '*.pyc' -x '__pycache__/*' -x '*/__pycache__/*' '*/__pycache__/' '*.bak' '.DS_Store' '*/.DS_Store' )
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
unzip -q "$ZIP" -d "$TMP"
bash "$ROOT/tools/test_installer.sh" "$TMP"
for probe in "$TMP"/*/scripts/run_indirect_prompt_injection_probe.py; do
  "$PY" "$probe" validate-assets
  "$PY" "$(dirname "$probe")/check_review_form_note_sync.py"
done
unzip -q "$ROOT/academic-research-skills-plugin-v$PORT_VERSION.zip" -d "$TMP/plugin"
plugin="$TMP/plugin/academic-research-skills"
for skill in "$plugin"/skills/*; do diff -qr "$skill" "$TMP/$(basename "$skill")"; done
agy="${AGY:-$(command -v agy || printf '%s' "$HOME/.gemini/bin/agy")}"
if [[ -x "$agy" ]]; then
  "$agy" plugin validate --strict "$plugin"
elif [[ "${REQUIRE_AGY:-0}" == 1 ]]; then
  echo "Antigravity CLI required"; exit 1
else
  echo "SKIP: agy unavailable"
fi
"$PY" "$ROOT/tools/validate_package.py" --root "$TMP" > "$TMP/validation.log" 2>&1 || {
  echo "Round-trip validation FAILED"; tail -30 "$TMP/validation.log"; exit 1; }
tail -1 "$TMP/validation.log"
echo "zip: $ZIP ($(du -h "$ZIP" | cut -f1))"

if [ "${1:-}" = "--with-upstream-pytest" ]; then
  echo "== [extra] Upstream pytest suite =="
  # The suite spawns subprocesses via bare `python`; the venv must be on PATH
  # so those subprocesses see the installed test dependencies.
  ( cd "$ROOT/upstream" \
    && PATH="$(dirname "$(command -v "$PY")"):$PATH" "$PY" -m pytest scripts/ tests/ -q --tb=line -p no:cacheprovider )
fi

echo "ALL TEST LAYERS PASSED"
