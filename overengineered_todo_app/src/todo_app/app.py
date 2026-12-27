import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from todo_app.settings import ServerConfig

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Server started on port %d", ServerConfig().port)
    yield


app = FastAPI(description="Todo API", lifespan=lifespan)
