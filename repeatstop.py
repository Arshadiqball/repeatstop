"""A sample is kept only when it has not started repeating the prompt."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['collapsewatch']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import collapsewatch

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, samples):
    if collapsewatch.halt(samples, "be brief"):
        return _refuse("collapse")
    return _keep(directory, samples[-1])
