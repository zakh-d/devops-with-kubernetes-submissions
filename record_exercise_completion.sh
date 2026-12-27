#!/bin/sh

EXERCISE="$1"

if [ -z "$EXERCISE" ]; then
    echo "Usage: $0 <exercise>" >&2
    exit 1
fi

if grep -qF -- "- [$EXERCISE](" README.md; then
    echo "Exercise $EXERCISE is already recorded in README.md"
    exit 0
fi

echo "- [$EXERCISE](https://github.com/zakh-d/devops-with-kubernetes-submissions/releases/tag/$EXERCISE)" >> README.md
