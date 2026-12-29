#!/usr/bin/env bash
# Compare committed build inputs, including same-version digest bumps. The
# default branch also moves for unrelated images and generated documentation.
set -euo pipefail
service=${1:?service required}
candidate=${2:?candidate commit required}
target=${3:?target commit required}
[[ $service =~ ^[a-z0-9][a-z0-9-]*$ ]] || exit 2
git cat-file -e "$target:$service/Dockerfile"
git cat-file -e "$candidate:$service/Dockerfile"
if git diff --quiet "$candidate" "$target" -- "$service/" \
    ":(exclude)$service/README.md" ".github/workflows/$service.yml" \
    .github/workflows/build-image.yml scripts/publication-current.sh scripts/run-structure-tests.sh; then
  echo true
else
  rc=$?
  [[ $rc == 1 ]] || exit "$rc"
  echo false
fi
