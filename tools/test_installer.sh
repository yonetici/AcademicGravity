#!/usr/bin/env bash
# Runs against the source tree or the actual unpacked release.
set -euo pipefail
unset CDPATH
pkg="$(cd "${1:-$(dirname "$0")/../antigravity}" && pwd -P)"
installer="$pkg/install.sh"
test -x "$installer"
bash -n "$installer"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export HOME="$tmp/home"
mkdir "$tmp/work space"
cd "$tmp/work space"
reject() {
  if "$installer" "$@" </dev/null >/dev/null 2>&1; then
    echo "Unexpected success: $*" >&2
    exit 1
  fi
}
reject --workspace --global
reject --dir
reject --dir --only
reject --unknown
reject --only
reject --workspace --only deep-research,
reject --workspace --only deep-research,deep-research
reject --workspace --only deep-research,missing
reject --workspace --only ../academic-paper
reject --dir "$pkg" --only sr-screener
reject --dir "$pkg/academic-paper" --only academic-paper
reject
if printf '9\n' | "$installer" >/dev/null 2>&1; then exit 1; fi
test ! -e "$HOME"
test ! -e .agents
"$installer" --global
for s in academic-paper academic-paper-reviewer academic-pipeline deep-research sr-screener; do
  diff -qr "$pkg/$s" "$HOME/.gemini/config/skills/$s"
done
printf '2\n' | "$installer" --only deep-research
test -f .agents/skills/deep-research/SKILL.md
test ! -e .agents/skills/sr-screener
touch .agents/skills/deep-research/local-edit
"$installer" --workspace --only deep-research,sr-screener
test -f .agents/.academicgravity-backup.*/deep-research/local-edit
test ! -e .agents/skills/deep-research/local-edit
test -f .agents/skills/sr-screener/SKILL.md
"$installer" --dir 'custom path' --only academic-paper
test -f 'custom path/academic-paper/SKILL.md'
ln -s "$HOME" 'custom path/sr-screener'
reject --dir 'custom path' --only sr-screener
# Simulate a rename failure after the first replacement.
mkdir bin
cat > bin/mv <<'SCRIPT'
#!/bin/bash
case "$1" in */.academicgravity-stage.*/sr-screener) exit 1 ;; esac
exec /bin/mv "$@"
SCRIPT
chmod +x bin/mv
touch .agents/skills/{deep-research,sr-screener}/original
PATH="$PWD/bin:$PATH" reject --workspace --only deep-research,sr-screener
test -f .agents/skills/deep-research/original
test -f .agents/skills/sr-screener/original
echo "Installer checks passed"
