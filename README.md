# Defect Detection MVP

## Project Overview
This repository delivers a focused MVP for few-shot visual defect detection in smart
manufacturing. The solution combines a localization stage with a similarity-based classifier
to enable defect recognition with limited labeled data. The MVP ships with a FastAPI backend
and a lightweight React dashboard to demonstrate a complete end-to-end flow.

## Vision
Enable manufacturers to deploy accurate defect detection with minimal labeled data and fast
iteration cycles. The long-term vision is a production-ready system that adapts to new SKUs
and defect types with minimal retraining, running reliably on edge hardware.

## Impact
- Reduces labeling cost by supporting few-shot learning workflows.
- Shortens time-to-deploy for new product lines.
- Provides a practical feedback loop for annotation and retraining.

## Core Approach
The MVP is designed around a two-stage pipeline:
1) Localization (YOLO-style detector) to find the region of interest.
2) Similarity-based classification (Siamese encoder) to compare defects against reference
	embeddings.

In this MVP, the inference logic is a deterministic mock so the pipeline can be demonstrated
without heavy model dependencies.

## Features
- `POST /predict` for image submission and defect prediction
- `POST /annotate` for labeling existing images
- `POST /retrain` to trigger a retraining workflow (stub)
- React dashboard for uploads, logs, and retrain triggers

## Architecture
- Backend: FastAPI service with image upload handling and JSONL logging
- Frontend: Static React UI served by the backend
- Storage: Local `uploads/` for images and `data/` for logs

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open http://127.0.0.1:8000 to use the dashboard.

## API Endpoints
- `POST /predict` accepts a file upload and returns a prediction payload
- `GET /logs` returns recent predictions
- `POST /annotate` stores an annotation for an image ID
- `POST /retrain` queues a retraining run (stub implementation)

## Repository Layout
- `backend/` API, inference stubs, and logging utilities
- `frontend/` static UI assets
- `data/` JSONL logs (ignored by git, placeholder kept)
- `uploads/` image uploads (ignored by git, placeholder kept)

## Future Work
- Replace mock inference with YOLOv8 + Siamese model execution
- Add training pipelines, dataset management, and metrics reporting
- Integrate DINOv2 backbone and supervised contrastive learning
- Add anomaly memory bank to improve recall on unseen defects
- Edge deployment with ONNX and TensorRT (FP16, optional INT8)
- Harden storage with SQLite or object storage for production
- Extend UI with model health, metrics dashboards, and user roles

## Notes
- Uploaded images are stored locally in `uploads/` and logs in `data/`.
- This MVP is intentionally lightweight to keep setup fast and reproducible.
