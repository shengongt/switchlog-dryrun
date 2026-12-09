"""HTTP sync API for switchlog, so snapshots can be read and saved from other devices."""

from __future__ import annotations

from dataclasses import asdict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from . import storage
from .models import Snapshot

app = FastAPI(title="switchlog")


class SnapshotIn(BaseModel):
    task: str
    next_step: str | None = None
    notes: str | None = None
    links: list[str] = []
    tags: list[str] = []


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/snapshots")
def list_snapshots(limit: int | None = None, tag: str | None = None) -> list[dict]:
    conn = storage.connect()
    return [asdict(s) for s in storage.list_snapshots(conn, limit=limit, tag=tag)]


@app.get("/snapshots/{snapshot_id}")
def get_snapshot(snapshot_id: int) -> dict:
    snap = storage.get(storage.connect(), snapshot_id)
    if snap is None:
        raise HTTPException(status_code=404, detail="Snapshot not found")
    return asdict(snap)


@app.post("/snapshots", status_code=201)
def save_snapshot(body: SnapshotIn) -> dict:
    snap = storage.save(storage.connect(), Snapshot(**body.model_dump()))
    return asdict(snap)
