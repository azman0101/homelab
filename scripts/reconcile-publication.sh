#!/usr/bin/env bash
# Run only in the writer's disposable checkout of main. Never replay a
# generated README patch over a newer publication.
set -euo pipefail
git config user.name 'github-actions[bot]'
git config user.email 'github-actions[bot]@users.noreply.github.com'

if [[ -n ${SERVICE:-} ]]; then
  : "${VERSION:?}" "${DIGEST:?}" "${GITHUB_SHA:?}"
  git fetch --no-tags --depth=1 origin "$GITHUB_SHA"
fi

for attempt in {1..8}; do
  git fetch --no-tags --depth=1 origin refs/heads/main
  git reset --hard FETCH_HEAD

  if [[ -n ${SERVICE:-} ]]; then
    current=$(bash scripts/publication-current.sh "$SERVICE" "$GITHUB_SHA" HEAD)
    if [[ $current == true ]]; then
      scripts/update-image-ref.sh published "$SERVICE" "$VERSION" "$DIGEST"
    else
      echo "::notice::Ignoring superseded publication for $SERVICE at $GITHUB_SHA"
    fi
  else
    python3 scripts/update-publication-badges.py
    git add .github/badges
  fi

  # Derive pending versions and upstream pins even when a release already exists.
  for file in */Dockerfile; do
    service=${file%/Dockerfile}
    upstream=$(awk '/^FROM[[:space:]]/ {image=$2} END {print image}' "$file")
    version=${upstream%@*}
    version=${version##*:}
    if [[ $version == [0-9]* ]]; then version=v$version; fi
    scripts/update-image-ref.sh pending "$service" "$version"
    if [[ -f $service/README.md ]]; then
      UPSTREAM_IMG="$upstream" perl -i -0777 -pe \
        's/(^## Upstream image\s*\n```\n).*?(\n```)/$1$ENV{UPSTREAM_IMG}$2/ms' "$service/README.md"
      git add "$service/README.md"
    fi
  done
  git add README.md
  if git diff --cached --quiet; then exit 0; fi
  git commit -m 'docs: reconcile publication metadata [skip ci]'
  if git push origin HEAD:main; then exit 0; fi
  if (( attempt < 8 )); then
    cap=$((attempt < 5 ? 2 ** attempt : 30))
    sleep $((1 + RANDOM % cap))
  fi
done
echo 'Could not push publication metadata after 8 attempts' >&2
exit 1
