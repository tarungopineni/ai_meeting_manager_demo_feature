import logging
import os
from contextlib import asynccontextmanager
from time import perf_counter

module_started = perf_counter()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from starlette.concurrency import run_in_threadpool

from .database import Base, engine

router_started = perf_counter()
from .routers import auth, users, tasks, meetings
router_import_seconds = perf_counter() - router_started
logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(_: FastAPI):
    logger.info(
        "Startup imports took %.3fs (routers %.3fs)",
        module_import_seconds,
        router_import_seconds,
    )
    started = perf_counter()
    if os.getenv("AUTO_CREATE_SCHEMA", "true").strip().lower() not in {"0", "false", "no"}:
        await run_in_threadpool(Base.metadata.create_all, bind=engine)
        logger.info("Database schema bootstrap took %.3fs", perf_counter() - started)
    else:
        logger.info("Database schema bootstrap disabled")
    logger.info("Startup lifespan took %.3fs", perf_counter() - started)
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/ready")
def readiness():
    started = perf_counter()
    try:
        with engine.connect() as connection:
            connected = perf_counter()
            connection.execute(text("SELECT 1"))
        logger.debug(
            "Readiness DB checkout %.3fs, query %.3fs",
            connected - started,
            perf_counter() - connected,
        )
    except SQLAlchemyError:
        logger.warning("Database readiness check failed after %.3fs", perf_counter() - started)
        raise HTTPException(status_code=503, detail="Database unavailable") from None
    return {"status": "ready"}

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",

    # Vercel frontends
    "https://ai-meeting-manager-5yma.vercel.app",
    "https://ai-meeting-manager.vercel.app",
    "https://ai-meeting-manager-demo-feature.vercel.app",

    # Render frontend
    "https://ai-meeting-manager-frontend.onrender.com",
]

env_origins = os.getenv("ALLOWED_ORIGINS")
if env_origins:
    origins.extend(
        [o.strip() for o in env_origins.split(",") if o.strip()]
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(meetings.router)

module_import_seconds = perf_counter() - module_started
