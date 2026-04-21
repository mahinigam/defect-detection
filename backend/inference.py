from __future__ import annotations

from dataclasses import dataclass


LABELS = ["scratch", "dent", "contamination", "ok"]


@dataclass
class InferenceResult:
    label: str
    score: float


def run_inference(filename: str) -> InferenceResult:
    """Return a deterministic mock prediction based on filename."""
    seed = sum(filename.encode("utf-8"))
    label = LABELS[seed % len(LABELS)]
    score = 0.6 + ((seed % 40) / 100)
    return InferenceResult(label=label, score=round(score, 3))
