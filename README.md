# Defect Detection MVP

This MVP implements the project brief: YOLOv8-style localization + Siamese similarity
classification, with a simple FastAPI backend and a React-based dashboard.

## Features
- `POST /predict` for image submission and defect prediction
- `POST /annotate` for labeling existing images
- `POST /retrain` to trigger a retraining workflow (stub)
- Lightweight React dashboard served from FastAPI

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open http://127.0.0.1:8000 to use the dashboard.

## Notes
- The inference logic is a deterministic mock to keep the MVP lightweight.
- Uploaded images are stored in `uploads/` and logs in `data/`.
