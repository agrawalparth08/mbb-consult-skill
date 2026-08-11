#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  ./install.sh codex|claude|hermes|opencode [--force]
  ./install.sh path /absolute/path/to/skills [--force]

Copies mbb-consult into the selected harness's skills directory.
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 2
fi

harness=$1
shift
custom_root=""
if [[ "$harness" == "path" ]]; then
  if [[ $# -lt 1 ]]; then
    usage
    exit 2
  fi
  custom_root=$1
  shift
fi

force=false
if [[ ${1:-} == "--force" ]]; then
  force=true
  shift
fi
if [[ $# -ne 0 ]]; then
  usage
  exit 2
fi

case "$harness" in
  codex) root="${CODEX_HOME:-$HOME/.codex}/skills" ;;
  claude) root="$HOME/.claude/skills" ;;
  hermes) root="${HERMES_HOME:-$HOME/.hermes}/skills" ;;
  opencode) root="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills" ;;
  path) root="$custom_root" ;;
  *)
    echo "Unknown harness: $harness" >&2
    usage >&2
    exit 2
    ;;
esac

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
source_dir="$script_dir/mbb-consult"

if [[ ! -f "$source_dir/SKILL.md" ]]; then
  echo "Canonical skill not found: $source_dir/SKILL.md" >&2
  exit 1
fi

mkdir -p -- "$root"
root=$(CDPATH= cd -- "$root" && pwd)
target_dir="$root/mbb-consult"

if [[ "$target_dir" == "$source_dir" ]]; then
  echo "Refusing to install the skill over its canonical source directory." >&2
  exit 1
fi

if [[ -e "$target_dir" || -L "$target_dir" ]]; then
  if [[ "$force" != true ]]; then
    echo "Refusing to replace existing installation: $target_dir" >&2
    echo "Rerun with --force after reviewing local changes." >&2
    exit 1
  fi
  rm -rf -- "$target_dir"
fi

cp -R -- "$source_dir" "$target_dir"
echo "Installed mbb-consult for $harness at $target_dir"
