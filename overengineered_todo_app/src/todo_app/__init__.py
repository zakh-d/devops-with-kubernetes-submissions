import uvicorn

from todo_app.logging_config import build_log_config
from todo_app.settings import ServerConfig


def main() -> None:
    cfg = ServerConfig()
    uvicorn.run(
        "todo_app.app:app",  # import string, required for multiple workers
        host="0.0.0.0",
        port=cfg.port,
        workers=cfg.workers,
        log_config=build_log_config(cfg.log_level),
    )
