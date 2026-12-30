import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from todo_app.settings import ServerConfig

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Server started on port %d", ServerConfig().port)
    yield


app = FastAPI(description="Todo API", lifespan=lifespan)

# Mounted at "/", so API routes must be declared above this to take precedence
static_dir = ServerConfig().static_dir
if static_dir.is_dir():
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")
else:
    logger.warning("No frontend build in %s, serving the API only", static_dir)
