from pathlib import Path

from pydantic_settings import BaseSettings


class ServerConfig(BaseSettings):
    port: int = 8000
    log_level: str = "INFO"
    workers: int = 1
    static_dir: Path = Path("frontend/dist")  # output of `npm run build`
