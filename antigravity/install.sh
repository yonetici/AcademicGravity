#!/usr/bin/env bash
# install.sh — Academic Research Skills (Antigravity Edition) kurulumu / installer
#
# Kullanım / Usage:
#   ./install.sh                # etkileşimli / interactive
#   ./install.sh --global       # ~/.gemini/config/skills/   (tüm projeler / all projects)
#   ./install.sh --workspace    # <cwd>/.agents/skills/      (sadece bu proje / this project only)
#   ./install.sh --dir <path>   # özel hedef / custom skills directory
#   ./install.sh --only deep-research,sr-screener
#
# Hedef platform: Google Antigravity (App / IDE / CLI).
# Skill klasörleri doğrudan skills dizinine kopyalanır; her klasör
# kendi kendine yeterlidir (SKILL.md + paketlenmiş kaynaklar).
set -euo pipefail
unset CDPATH

HERE="$(cd -P -- "$(dirname "$0")" && pwd -P)"
ALL=(academic-paper academic-paper-reviewer academic-pipeline deep-research sr-screener)
SKILLS=("${ALL[@]}")
die() { echo "Hata / Error: $*" >&2; exit 2; }
scope() {
  [ -z "$MODE" ] || die "Tek kapsam seçin / choose one scope"
  MODE="$1"
}
argument() {
  [[ -n "${2:-}" && "$2" != -* ]] || die "$1 için değer gerekli / value required"
}

MODE=""; TARGET_DIR=""; ONLY=""
while [ $# -gt 0 ]; do
  case "$1" in
    --global) scope global ;;
    --workspace) scope workspace ;;
    --dir) scope custom; argument "$@"; TARGET_DIR="$2"; shift ;;
    --only) argument "$@"; [ -z "$ONLY" ] || die "Repeated --only"; ONLY="$2"; shift ;;
    -h|--help) echo "install.sh [--global | --workspace | --dir PATH] [--only NAME[,NAME...]]"; exit 0 ;;
    *) die "Bilinmeyen seçenek / unknown option: $1" ;;
  esac
  shift
done

if [ -n "$ONLY" ]; then
  [[ "$ONLY" =~ ^[a-z-]+(,[a-z-]+)*$ ]] || die "Invalid --only"
  IFS=',' read -r -a SKILLS <<< "$ONLY"
fi

seen=" "
for s in "${SKILLS[@]}"; do
  [[ " ${ALL[*]} " == *" $s "* ]] || die "Unknown skill: $s"
  [[ "$seen" != *" $s "* ]] || die "Duplicate skill: $s"
  seen+="$s "
  [[ -f "$HERE/$s/SKILL.md" && ! -L "$HERE/$s" ]] || die "Missing skill: $s"
done

if [ -z "$MODE" ]; then
  printf "1) Global   2) Workspace\nSeçim / choice [1/2]: "
  read -r ANSWER || die "No input"
  case "$ANSWER" in
    1) MODE=global ;;
    2) MODE=workspace ;;
    *) die "1 veya 2 seçin / choose 1 or 2" ;;
  esac
fi
case "$MODE" in
  global) TARGET_DIR="${HOME:?}/.gemini/config/skills" ;;
  workspace) TARGET_DIR="$(pwd -P)/.agents/skills" ;;
esac

mkdir -p -- "$TARGET_DIR"
TARGET_DIR="$(cd -P -- "$TARGET_DIR" && pwd -P)"
[[ "$TARGET_DIR" != / && "$TARGET_DIR" != "$HERE" ]] || die "Unsafe target: $TARGET_DIR"
for s in "${ALL[@]}"; do
  [[ "$TARGET_DIR/" != "$HERE/$s/"* ]] || die "Target inside source: $s"
done
for s in "${SKILLS[@]}"; do
  dest="$TARGET_DIR/$s"
  [[ ! -L "$dest" && ( ! -e "$dest" || -d "$dest" ) ]] || die "Unsafe destination: $dest"
  [[ "$HERE/" != "$dest/"* ]] || die "Source inside target: $s"
done
echo "Hedef / target: $TARGET_DIR"

# Copy everything before replacing any installed skill. Preserve local edits.
stage="$(mktemp -d "$TARGET_DIR/.academicgravity-stage.XXXXXX")"
backup=""
rollback() {
  local s
  for s in "${SKILLS[@]}"; do
    if [[ ! -e "$stage/$s" && -d "$TARGET_DIR/$s" ]]; then
      mv "$TARGET_DIR/$s" "$stage/$s" || return 1
    fi
    if [[ -n "$backup" && -d "$backup/$s" ]]; then
      mv "$backup/$s" "$TARGET_DIR/$s" || return 1
    fi
  done
  rm -rf "$stage"
}
trap 'rm -rf "$stage"' EXIT
for s in "${SKILLS[@]}"; do
  cp -R "$HERE/$s" "$stage/$s"
  if [[ -d "$TARGET_DIR/$s" && -z "$backup" ]]; then
    backup="$(mktemp -d "$TARGET_DIR/../.academicgravity-backup.XXXXXX")"
    echo "Yedek / backup: $backup"
  fi
done
trap rollback EXIT
for s in "${SKILLS[@]}"; do
  if [[ -d "$TARGET_DIR/$s" ]]; then
    mv "$TARGET_DIR/$s" "$backup/$s"
  fi
  mv "$stage/$s" "$TARGET_DIR/$s"
done
trap - EXIT
rmdir "$stage"
echo "Kuruldu / installed: ${SKILLS[*]}"
echo "Doğrulama / verify: What skills are available?"
