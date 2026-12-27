#!/bin/sh
set -e

TAG="$1"

if [ -z "$TAG" ]; then
    echo "Usage: $0 <tag>" >&2
    exit 1
fi

if ! git rev-parse -q --verify "refs/tags/$TAG" >/dev/null; then
    echo "Tag $TAG does not exist locally. Create it with: git tag $TAG" >&2
    exit 1
fi

git push origin "refs/tags/$TAG"

if gh release view "$TAG" >/dev/null 2>&1; then
    echo "Release $TAG already exists"
    exit 0
fi

gh release create "$TAG" --verify-tag --title "$TAG" --generate-notes
