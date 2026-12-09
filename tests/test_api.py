from fastapi.testclient import TestClient

from switchlog.api import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_save_then_list():
    created = client.post("/snapshots", json={"task": "review PR", "tags": ["work"]})
    assert created.status_code == 201
    listed = client.get("/snapshots", params={"tag": "work"}).json()
    assert [s["task"] for s in listed] == ["review PR"]


def test_unknown_snapshot_is_404():
    assert client.get("/snapshots/999").status_code == 404
