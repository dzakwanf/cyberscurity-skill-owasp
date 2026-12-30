#!/usr/bin/env bash
set -euo pipefail

# Seamless installer for OWASP Cheat Sheet Series Antigravity Skills.
# Usage:
#   ./install.sh [options]
#   curl -fsSL <raw-url>/install.sh | bash -s -- [options]

SCRIPT_NAME="$(basename "${BASH_SOURCE[0]:-install.sh}")"
REPO_TARBALL_URL="${OWASP_SKILLS_TARBALL_URL:-https://github.com/dzakwanf/cyberscurity-skill-owasp/archive/refs/heads/main.tar.gz}"

# Defaults
MODE="global"            # global | project | custom
TARGET_DIR=""
ONLY_LIST=""
MASTER_ONLY=0
DO_LIST=0
DO_UNINSTALL=0
FORCE=0
DRY_RUN=0
TMP_DIR=""

# Colors (disabled when not a TTY or NO_COLOR is set)
if [[ -t 1 && -z "${NO_COLOR:-}" ]]; then
  C_RESET='\033[0m'
  C_BOLD='\033[1m'
  C_GREEN='\033[0;32m'
  C_BLUE='\033[0;34m'
  C_YELLOW='\033[0;33m'
  C_RED='\033[0;31m'
else
  C_RESET=''
  C_BOLD=''
  C_GREEN=''
  C_BLUE=''
  C_YELLOW=''
  C_RED=''
fi

info()  { printf "%b[info]%b %s\n" "$C_BLUE" "$C_RESET" "$*"; }
ok()    { printf "%b[ok]%b   %s\n" "$C_GREEN" "$C_RESET" "$*"; }
warn()  { printf "%b[warn]%b %s\n" "$C_YELLOW" "$C_RESET" "$*" >&2; }
err()   { printf "%b[err]%b  %s\n" "$C_RED" "$C_RESET" "$*" >&2; }

cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

usage() {
  cat <<EOF
${C_BOLD}OWASP Cheat Sheet Series — Antigravity Skills Installer${C_RESET}

Usage:
  ./${SCRIPT_NAME} [options]

Install Location:
  --global             Install to ~/.gemini/config/skills (default)
  --project [DIR]      Install to <DIR>/.agents/skills (default: current directory)
  --target <DIR>       Install to a custom skills directory

Selection:
  --all                Install all skills (master + 138 per-section skills) [default]
  --master-only        Install only the compact master skill (owasp-cheatsheets)
  --only <a,b,c>       Install only comma-separated skills (prefix 'owasp-' optional)
  --list               List all available skills and exit

Actions & Behavior:
  --uninstall          Remove installed owasp-* skills from the target directory
  --force              Overwrite existing skill directories without skipping
  --dry-run            Preview changes without copying or deleting files
  -h, --help           Show this help message

Examples:
  ./${SCRIPT_NAME}
  ./${SCRIPT_NAME} --master-only
  ./${SCRIPT_NAME} --project . --only authorization,sql-injection-prevention,xss-filter-evasion
  ./${SCRIPT_NAME} --project /path/to/my-app
  ./${SCRIPT_NAME} --list
  ./${SCRIPT_NAME} --uninstall --global

Environment:
  OWASP_SKILLS_TARBALL_URL  Tarball URL used when running standalone via curl | bash
  NO_COLOR                  Disable colored output
EOF
}

# Parse arguments
while [[ $# -gt 0 ]]; do
  case "$1" in
    --global)
      MODE="global"
      shift
      ;;
    --project)
      MODE="project"
      if [[ $# -ge 2 && "$2" != -* ]]; then
        TARGET_DIR="$2"
        shift 2
      else
        TARGET_DIR="$(pwd)"
        shift
      fi
      ;;
    --target)
      [[ $# -ge 2 ]] || { err "--target requires a directory path"; exit 1; }
      MODE="custom"
      TARGET_DIR="$2"
      shift 2
      ;;
    --all)
      MASTER_ONLY=0
      ONLY_LIST=""
      shift
      ;;
    --master-only)
      MASTER_ONLY=1
      ONLY_LIST=""
      shift
      ;;
    --only)
      [[ $# -ge 2 ]] || { err "--only requires a comma-separated list of skill names"; exit 1; }
      ONLY_LIST="$2"
      MASTER_ONLY=0
      shift 2
      ;;
    --list)
      DO_LIST=1
      shift
      ;;
    --uninstall)
      DO_UNINSTALL=1
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      err "Unknown option: $1"
      echo "Run './${SCRIPT_NAME} --help' for usage." >&2
      exit 1
      ;;
  esac
done

# Resolve target directory
case "$MODE" in
  global)
    DEST_DIR="${HOME}/.gemini/config/skills"
    ;;
  project)
    DEST_DIR="${TARGET_DIR%/}/.agents/skills"
    ;;
  custom)
    DEST_DIR="${TARGET_DIR%/}"
    ;;
esac

# Handle uninstall directly (does not need source skills directory)
if [[ "$DO_UNINSTALL" -eq 1 ]]; then
  if [[ ! -d "$DEST_DIR" ]]; then
    warn "Target directory does not exist: $DEST_DIR"
    exit 0
  fi

  removed=0
  if [[ -n "$ONLY_LIST" ]]; then
    IFS=',' read -r -a requested <<< "$ONLY_LIST"
    for raw in "${requested[@]}"; do
      name="$(printf '%s' "$raw" | tr '[:upper:]' '[:lower:]' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
      [[ -z "$name" ]] && continue
      if [[ -d "${DEST_DIR}/${name}" ]]; then
        target="${DEST_DIR}/${name}"
      elif [[ "$name" != owasp-* && -d "${DEST_DIR}/owasp-${name}" ]]; then
        target="${DEST_DIR}/owasp-${name}"
      else
        target="${DEST_DIR}/${name}"
      fi
      if [[ -d "$target" ]]; then
        if [[ "$DRY_RUN" -eq 1 ]]; then
          info "[dry-run] Would remove $target"
        else
          rm -rf "$target"
        fi
        removed=$((removed + 1))
      else
        warn "Not found: $target"
      fi
    done
  else
    for d in "${DEST_DIR}"/owasp-*; do
      [[ -d "$d" ]] || continue
      if [[ "$DRY_RUN" -eq 1 ]]; then
        info "[dry-run] Would remove $d"
      else
        rm -rf "$d"
      fi
      removed=$((removed + 1))
    done
  fi

  if [[ "$DRY_RUN" -eq 1 ]]; then
    ok "Dry-run complete: would remove ${removed} skill(s) from ${DEST_DIR}"
  else
    ok "Removed ${removed} skill(s) from ${DEST_DIR}"
  fi
  exit 0
fi

# Locate source skills directory (local clone first, optional tarball fallback)
SCRIPT_DIR=""
if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

if [[ -n "$SCRIPT_DIR" && -d "${SCRIPT_DIR}/.agents/skills" ]]; then
  SRC_SKILLS_DIR="${SCRIPT_DIR}/.agents/skills"
elif [[ -d "$(pwd)/.agents/skills" ]]; then
  SRC_SKILLS_DIR="$(pwd)/.agents/skills"
elif [[ -n "$REPO_TARBALL_URL" ]]; then
  command -v curl >/dev/null 2>&1 || { err "curl is required for remote install"; exit 1; }
  command -v tar  >/dev/null 2>&1 || { err "tar is required for remote install"; exit 1; }
  TMP_DIR="$(mktemp -d)"
  info "Downloading skills archive from ${REPO_TARBALL_URL} ..."
  curl -fsSL "$REPO_TARBALL_URL" | tar -xz -C "$TMP_DIR" --strip-components=1
  if [[ ! -d "${TMP_DIR}/.agents/skills" ]]; then
    err "Archive did not contain .agents/skills/"
    exit 1
  fi
  SRC_SKILLS_DIR="${TMP_DIR}/.agents/skills"
else
  err "Could not find .agents/skills/ next to ${SCRIPT_NAME}."
  err "Clone the repository first, or set OWASP_SKILLS_TARBALL_URL to install remotely."
  exit 1
fi

# Build available skills list
ALL_SKILLS=()
for d in "${SRC_SKILLS_DIR}"/*; do
  [[ -d "$d" && -f "${d}/SKILL.md" ]] || continue
  ALL_SKILLS+=("$(basename "$d")")
done

if [[ "${#ALL_SKILLS[@]}" -eq 0 ]]; then
  err "No valid skills found in ${SRC_SKILLS_DIR}"
  exit 1
fi

if [[ "$DO_LIST" -eq 1 ]]; then
  printf "%bAvailable OWASP skills (%d):%b\n" "$C_BOLD" "${#ALL_SKILLS[@]}" "$C_RESET"
  for s in "${ALL_SKILLS[@]}"; do
    printf "  - %s\n" "$s"
  done
  exit 0
fi

# Determine selected skills
SELECTED=()
if [[ "$MASTER_ONLY" -eq 1 ]]; then
  if [[ -d "${SRC_SKILLS_DIR}/owasp-cheatsheets" ]]; then
    SELECTED=("owasp-cheatsheets")
  else
    err "Master skill 'owasp-cheatsheets' not found in ${SRC_SKILLS_DIR}"
    exit 1
  fi
elif [[ -n "$ONLY_LIST" ]]; then
  IFS=',' read -r -a requested <<< "$ONLY_LIST"
  for raw in "${requested[@]}"; do
    name="$(printf '%s' "$raw" | tr '[:upper:]' '[:lower:]' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
    [[ -z "$name" ]] && continue
    if [[ -d "${SRC_SKILLS_DIR}/${name}" && -f "${SRC_SKILLS_DIR}/${name}/SKILL.md" ]]; then
      SELECTED+=("$name")
    elif [[ "$name" != owasp-* && -d "${SRC_SKILLS_DIR}/owasp-${name}" && -f "${SRC_SKILLS_DIR}/owasp-${name}/SKILL.md" ]]; then
      SELECTED+=("owasp-${name}")
    else
      err "Skill not found: ${name} (run './${SCRIPT_NAME} --list' to see available skills)"
      exit 1
    fi
  done
else
  SELECTED=("${ALL_SKILLS[@]}")
fi

if [[ "${#SELECTED[@]}" -eq 0 ]]; then
  err "No skills selected to install."
  exit 1
fi

# Prevent copying onto itself when run with --project . inside the source repo
ABS_SRC="$(cd "$SRC_SKILLS_DIR" && pwd)"
mkdir -p "$DEST_DIR" 2>/dev/null || true
ABS_DEST="$(cd "$DEST_DIR" 2>/dev/null && pwd || printf '%s' "$DEST_DIR")"
if [[ "$ABS_SRC" == "$ABS_DEST" ]]; then
  warn "Source and destination are the same directory: $ABS_DEST"
  warn "Nothing to copy."
  exit 0
fi

info "Source:      ${SRC_SKILLS_DIR}"
info "Destination: ${DEST_DIR}"
info "Selected:    ${#SELECTED[@]} skill(s)"

if [[ "$DRY_RUN" -eq 0 ]]; then
  mkdir -p "$DEST_DIR"
fi

installed=0
skipped=0

for skill in "${SELECTED[@]}"; do
  src="${SRC_SKILLS_DIR}/${skill}"
  dst="${DEST_DIR}/${skill}"

  if [[ -d "$dst" ]]; then
    if [[ "$FORCE" -eq 1 ]]; then
      if [[ "$DRY_RUN" -eq 1 ]]; then
        info "[dry-run] Would overwrite ${skill}"
      else
        rm -rf "$dst"
        cp -R "$src" "$dst"
      fi
      installed=$((installed + 1))
    else
      skipped=$((skipped + 1))
    fi
  else
    if [[ "$DRY_RUN" -eq 1 ]]; then
      info "[dry-run] Would install ${skill}"
    else
      cp -R "$src" "$dst"
    fi
    installed=$((installed + 1))
  fi
done

echo ""
if [[ "$DRY_RUN" -eq 1 ]]; then
  ok "Dry-run complete: would install ${installed}, skip ${skipped} (use --force to overwrite)."
else
  ok "Done! Installed/updated: ${installed}, skipped (already existed): ${skipped}."
  [[ "$skipped" -gt 0 ]] && info "Tip: pass --force to overwrite existing skill directories."
fi

if [[ "${#SELECTED[@]}" -gt 20 && "$MASTER_ONLY" -eq 0 ]]; then
  echo ""
  info "Tip: If you want to keep your agent's context window lighter, consider:"
  info "     ./${SCRIPT_NAME} --master-only    (1 master skill with all 146 cheat sheets + search)"
  info "     ./${SCRIPT_NAME} --only authorization,sql-injection-prevention,rest-security"
fi

echo ""
info "Antigravity discovers skills automatically from:"
info "  Global:  ~/.gemini/config/skills/"
info "  Project: <repo>/.agents/skills/"
