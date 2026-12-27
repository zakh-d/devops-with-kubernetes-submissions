import uvicorn

from todo_app.app import app
from todo_app.logging_config import build_log_config
from todo_app.settings import ServerConfig


def main() -> None:
    cfg = ServerConfig()
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=cfg.port,
        log_config=build_log_config(cfg.log_level),
    )
