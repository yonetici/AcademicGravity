#!/usr/bin/env bash
# run_all_tests.sh — Antigravity dağıtımı için uçtan uca test turu.
#
# Katmanlar:
#   1) Yeniden derleme (tools/build_antigravity.py, patched varyant)
#   2) Paket doğrulama (tools/validate_package.py) — frontmatter, kapanış,
#      parite (patch-manifest üzerinden), IPI fixture'ları, gövde bütçesi
#   3) Upstream Agent Skills lint'i (description <= 1024)
#   4) Tetik-seti doğrulama (tools/evals/routing_conflicts.py --validate-only)
#   5) Zip paketleme + geri açma turu + açılan kopyanın yeniden doğrulanması
#
# Not: Upstream pytest süiti (pytest scripts/ tests/) ayrı, uzun süren bir
# turdur; bu betik onu kapsamaz. Opsiyonel flag:
#   --with-upstream-pytest   upstream süitini de koştur (PATH ayarlı)
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-$ROOT/.venv313/bin/python}"
[ -x "$PY" ] || PY=python3

# tek sürüm kaynağı (tools/version.env)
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
