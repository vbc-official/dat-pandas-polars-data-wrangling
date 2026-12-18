#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="203"
SKILL_SLUG="dat-pandas-polars-data-wrangling"
REPO_URL="https://github.com/vbc-official/dat-pandas-polars-data-wrangling.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Input Sources" "File paths (CSV, Parquet, JSON) or DataFrame schemas and approximate row counts."
  printf '  - %s: %s\n' "Target Engine" "Polars (preferred for speed/memory) or Pandas (if downstream library requires it)."
  printf '  - %s: %s\n' "Transformation Spec" "Required filters, joins, window functions, pivots, and derived columns."
  printf '  - %s: %s\n' "Output Contract" "Expected column names, dtypes, nullability, and output format (Parquet/CSV)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Clean, modular Polars or Pandas script with explicit input schema definitions."
  printf '%s\n' "2. [ ] Pre-join uniqueness and post-join row-count assertions."
  printf '%s\n' "3. [ ] Vectorized transformation pipeline free of Python row loops."
  printf '%s\n' "4. [ ] Typed Parquet or validated CSV output with summary row/null check logs."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
