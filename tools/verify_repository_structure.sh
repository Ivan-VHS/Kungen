#!/usr/bin/env bash
set -euo pipefail

repo="${GITHUB_REPOSITORY:-}"
repo="${repo##*/}"
repo="${repo:-$(basename "$PWD")}"
failures=0

require_file() {
  if [[ ! -f "$1" ]]; then
    printf '::error file=%s::required file is missing\n' "$1"
    failures=1
  fi
}
require_dir() {
  if [[ ! -d "$1" ]]; then
    printf '::error file=%s::required directory is missing\n' "$1"
    failures=1
  fi
}

for path in README.md LICENSE CONTRIBUTING.md SECURITY.md .gitignore .gitattributes .editorconfig mkdocs.yml requirements.txt docs/README.md docs/REPOSITORY_STRUCTURE_PROFILE.md tools/verify_repository_structure.sh .github/workflows/repository-structure.yml; do require_file "$path"; done
for path in docs data templates tools control-center .github/workflows; do require_dir "$path"; done

require_file "docs/REPOSITORY_REORGANIZATION_PLAN.md"

for required_link in "REPOSITORY_STRUCTURE_PROFILE.md" "REPOSITORY_REORGANIZATION_PLAN.md"; do
  if [[ ! -f "docs/README.md" ]] || ! grep -Fq -- "$required_link" "docs/README.md"; then
    printf '::error file=docs/README.md::documentation navigation link is missing: %s\n' "$required_link"
    failures=1
  fi
done

if ((failures)); then
  printf 'Repository structure validation failed for %s.\n' "$repo"
  exit 1
fi
printf 'Repository structure validation passed for %s.\n' "$repo"
