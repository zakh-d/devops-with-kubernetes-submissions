from pydantic_settings import BaseSettings


class ServerConfig(BaseSettings):
    port: int = 8000
    log_level: str = "INFO"
    workers: int = 1
