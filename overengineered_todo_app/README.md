# Todo app

## Docker

```sh
docker build -t todo_app .
docker run --rm -p 8000:8000 todo_app
```

The image runs 2 uvicorn workers. Set `WORKERS` to change that, and `PORT` or `LOG_LEVEL` to override the port and log level:

```sh
docker run --rm -e WORKERS=4 -e PORT=3000 -p 3000:3000 todo_app
```

## Build and publish to Docker Hub

```sh
./build_and_publish.sh <version>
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
