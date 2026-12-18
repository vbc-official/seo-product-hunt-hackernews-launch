#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="322"
SKILL_SLUG="seo-product-hunt-hackernews-launch"
REPO_URL="https://github.com/vbc-official/seo-product-hunt-hackernews-launch.git"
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
  printf '  - %s: %s\n' "Product & Technical Stack" "What the product does, how it works under the hood, repo/demo URL, and key engineering trade-offs."
  printf '  - %s: %s\n' "Maker Story & Motivation" "What specific problem forced you to build this and what existing tools got wrong."
  printf '  - %s: %s\n' "Target Launch Platforms" "Product Hunt only, Show HN only, or staggered multi-platform launch."
  printf '  - %s: %s\n' "Offer & Access Model" "Free tier, open-source license, interactive playground, or launch promo code."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Product Hunt launch kit (Title, Tagline, Description, 4-5 Gallery Slide specs, Maker Comment)."
  printf '%s\n' "2. [ ] Show HN launch kit (Factual Title, Technical First Comment, Demo-path check)."
  printf '%s\n' "3. [ ] Pre-written honest FAQ responses for common skeptical questions."
  printf '%s\n' "4. [ ] Compliance & traffic-readiness checklist."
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
