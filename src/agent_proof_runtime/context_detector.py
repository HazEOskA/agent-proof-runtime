"""Detector of shared context between hunter and verifier agents.
If prompt hash and model-id match, independence = False → UNKNOWN.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any


def hash_context(prompt: str, model_id: str, extra: str = "") -> str:
    payload = f"{model_id}|{prompt}|{extra}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def detect_shared_context(
    hunter_prompt: str,
    hunter_model: str,
    verifier_prompt: str,
    verifier_model: str,
    hunter_extra: str = "",
    verifier_extra: str = "",
) -> dict[str, Any]:
    h_hash = hash_context(hunter_prompt, hunter_model, hunter_extra)
    v_hash = hash_context(verifier_prompt, verifier_model, verifier_extra)
    same_model = hunter_model == verifier_model
    same_hash = h_hash == v_hash
    independent = not (same_model and same_hash)
    return {
        "hunter_hash": h_hash,
        "verifier_hash": v_hash,
        "same_model": same_model,
        "same_context_hash": same_hash,
        "independent": independent,
        "recommendation": "OK" if independent else "UNKNOWN_SHARED_CONTEXT",
        "note": "Shared model + identical context hash means agents can drift together. Decision must not rely on their agreement alone."
    }


def from_artifacts(hunter_art: dict, verifier_art: dict) -> dict[str, Any]:
    return detect_shared_context(
        hunter_art.get("prompt", ""),
        hunter_art.get("model_id", "unknown"),
        verifier_art.get("prompt", ""),
        verifier_art.get("model_id", "unknown"),
        hunter_art.get("context", ""),
        verifier_art.get("context", ""),
    )
