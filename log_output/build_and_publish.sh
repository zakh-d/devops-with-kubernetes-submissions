#!/bin/sh
# Usage: ./build_and_publish.sh [tag]
#   Builds and pushes 0x7d5/log_output:latest.
#   If a tag argument is given, also tags and pushes 0x7d5/log_output:<tag>.

set -e

IMAGE="0x7d5/log_output"
TAG="$1"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"
}

log "Starting build of ${IMAGE}:latest"
docker build -t "${IMAGE}:latest" .
log "Build finished: ${IMAGE}:latest"

log "Pushing ${IMAGE}:latest"
docker push "${IMAGE}:latest"
log "Push finished: ${IMAGE}:latest"

if [ -n "${TAG}" ]; then
    log "Tag argument provided: '${TAG}'"
    log "Tagging ${IMAGE}:latest as ${IMAGE}:${TAG}"
    docker tag "${IMAGE}:latest" "${IMAGE}:${TAG}"
    log "Pushing ${IMAGE}:${TAG}"
    docker push "${IMAGE}:${TAG}"
    log "Push finished: ${IMAGE}:${TAG}"
else
    log "No tag argument provided, skipping extra tag"
fi

log "Done"
