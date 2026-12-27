# Todo app

## Build and publish to Docker Hub

```sh
./build_and_publish.sh <version>
```

## Deploy on Kubernetes

```sh
kubectl apply -f manifests/deployment.yaml
```

The version is optional. Without it, the image is built and pushed as `0x7d5/todo_app:latest` only.

## Linting and formatting

A pre-commit hook lints Python code, sorts imports and formats it with [Ruff](https://docs.astral.sh/ruff/). Install the hook once per clone, from this directory:

```sh
uv run pre-commit install
```

If the hook changes a file or finds a problem it can't fix, the commit stops. Fix any reported problems, stage the changes and commit again.

To lint and format without committing:

```sh
uv run ruff check --fix .
uv run ruff format .
```
