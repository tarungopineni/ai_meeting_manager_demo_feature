import json
from contextlib import nullcontext

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.ai_dependencies import AIUnavailable
from backend.database import Base, get_db
from backend.models import Meetings
from backend.routers import meetings
from backend.routers.auth import get_current_user


@pytest.fixture
def meeting_api(monkeypatch, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'meetings.db'}")
    Base.metadata.create_all(engine)
    monkeypatch.setattr(meetings, "UPLOAD_DIR", str(tmp_path / "uploads"))
    monkeypatch.setattr(meetings, "content", json.dumps({"summary": "fixture", "tasks": []}))
    user = {"role": "coordinator", "is_demo": False}
    app = FastAPI()
    app.include_router(meetings.router)

    def session():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = session
    app.dependency_overrides[get_current_user] = lambda: user
    with TestClient(app) as client:
        yield client, engine, user
    engine.dispose()


def upload(client, **fields):
    return client.post("/meetings/create", data={"title": "Meeting", **fields},
                       files={"audio_file": ("meeting.wav", b"sample", "audio/wav")})


def test_fixture_upload_does_not_load_optional_dependencies(meeting_api, monkeypatch):
    client, engine, _ = meeting_api

    def unexpected():
        raise AssertionError("fixture upload attempted to initialize AI")

    monkeypatch.setattr(meetings, "whisper_module", unexpected)
    assert upload(client).status_code == 200
    with Session(engine) as db:
        assert db.query(Meetings).one().summary == "fixture"


def test_explicit_live_request_fails_without_dependencies(meeting_api, monkeypatch):
    client, engine, user = meeting_api

    def unavailable():
        raise AIUnavailable("Install requirements-ai.txt.")

    monkeypatch.setattr(meetings, "whisper_module", unavailable)
    response = upload(client, use_ai="true")
    assert response.status_code == 503
    assert response.json() == {"detail": "Install requirements-ai.txt."}
    user["is_demo"] = True
    assert upload(client, use_ai="true").status_code == 403
    with Session(engine) as db:
        assert db.query(Meetings).count() == 0


def test_live_request_stores_live_results(meeting_api, monkeypatch):
    client, engine, _ = meeting_api
    monkeypatch.setattr(meetings, "whisper_module", lambda: object())
    monkeypatch.setattr(meetings, "openai_client", nullcontext)
    monkeypatch.setattr(meetings, "transcribe_audio", lambda path: "live transcript")
    monkeypatch.setattr(
        meetings, "generate_summary",
        lambda *args: json.dumps({"summary": "live summary", "tasks": []}),
    )
    assert upload(client, use_ai="true").status_code == 200
    with Session(engine) as db:
        meeting = db.query(Meetings).one()
        assert (meeting.transcript, meeting.summary) == ("live transcript", "live summary")
