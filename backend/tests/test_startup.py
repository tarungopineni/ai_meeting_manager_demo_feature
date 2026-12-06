import asyncio

import pytest
from fastapi import HTTPException
from sqlalchemy.exc import OperationalError

from backend import main


def test_health_does_not_access_database(monkeypatch):
    def fail():
        raise AssertionError("health checked the database")

    monkeypatch.setattr(main.engine, "connect", fail)
    assert asyncio.run(main.health()) == {"status": "ok"}


def test_readiness_returns_503_without_connection_details(monkeypatch):
    def fail():
        raise OperationalError(None, None, RuntimeError("private connection details"))

    monkeypatch.setattr(main.engine, "connect", fail)
    with pytest.raises(HTTPException) as failure:
        main.readiness()
    assert failure.value.status_code == 503
    assert failure.value.detail == "Database unavailable"


def test_schema_bootstrap_can_be_skipped(monkeypatch):
    def fail(*args, **kwargs):
        raise AssertionError("schema bootstrap was called")

    monkeypatch.setattr(main.Base.metadata, "create_all", fail)
    monkeypatch.setenv("AUTO_CREATE_SCHEMA", "false")

    async def start():
        async with main.lifespan(main.app):
            pass

    asyncio.run(start())
