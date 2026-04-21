from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any, Optional
from uuid import uuid4

from fastapi import BackgroundTasks, FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .inference import run_inference
from .storage import append_jsonl, read_jsonl_tail
from .training import run_retrain

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
UPLOAD_DIR = ROOT_DIR / "uploads"
FRONTEND_DIR = ROOT_DIR / "frontend"

PREDICTIONS_LOG = DATA_DIR / "predictions.jsonl"
ANNOTATIONS_LOG = DATA_DIR / "annotations.jsonl"
RETRAIN_LOG = DATA_DIR / "retrain.jsonl"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Defect Detection MVP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


class AnnotationRequest(BaseModel):
    image_id: str
    label: str
    notes: Optional[str] = None


class RetrainRequest(BaseModel):
    triggered_by: Optional[str] = None
    note: Optional[str] = None


@app.get("/")
def serve_index() -> HTMLResponse:
    index_path = FRONTEND_DIR / "index.html"
    if index_path.exists():
        return HTMLResponse(index_path.read_text(encoding="utf-8"))
    return HTMLResponse("<h1>Frontend not found</h1>")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)) -> dict[str, Any]:
    suffix = Path(file.filename).suffix
    image_id = uuid4().hex
    saved_name = f"{image_id}{suffix}"
    saved_path = UPLOAD_DIR / saved_name

    contents = await file.read()
    saved_path.write_bytes(contents)

    result = run_inference(saved_name)
    record = {
        "id": image_id,
        "filename": file.filename,
        "stored_as": saved_name,
        "label": result.label,
        "score": result.score,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    append_jsonl(PREDICTIONS_LOG, record)
    return record


@app.get("/logs")
def logs(limit: int = 25) -> list[dict[str, Any]]:
    return read_jsonl_tail(PREDICTIONS_LOG, limit)


@app.post("/annotate")
def annotate(payload: AnnotationRequest) -> dict[str, Any]:
    record = {
        "id": payload.image_id,
        "label": payload.label,
        "notes": payload.notes,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    append_jsonl(ANNOTATIONS_LOG, record)
    return record


@app.post("/retrain")
def retrain(payload: RetrainRequest, background_tasks: BackgroundTasks) -> dict[str, Any]:
    retrain_id = uuid4().hex
    request_payload = {
        "id": retrain_id,
        "triggered_by": payload.triggered_by,
        "note": payload.note,
    }
    background_tasks.add_task(run_retrain, request_payload, RETRAIN_LOG)
    return {"id": retrain_id, "status": "queued"}
