import os
from pathlib import Path

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

VERSION = (Path(__file__).resolve().parent.parent / "VERSION").read_text().strip()


def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": VERSION}


def test_version_independent_of_cwd(tmp_path, monkeypatch):
    # /version must resolve VERSION relative to the package, not the process CWD.
    monkeypatch.chdir(tmp_path)
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": VERSION}
