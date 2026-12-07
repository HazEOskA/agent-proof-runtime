"""PoC receipt runner for deterministic evidence of vulnerability.
Runs poc_checks.py and produces a receipt with exit_code.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def run_poc(target_dir: Path, mode: str, poc_script: str = "poc_checks.py") -> dict[str, Any]:
    """Run the PoC and return a receipt with exit_code and hashes."""
    poc_path = target_dir / poc_script
    if not poc_path.is_file():
        return {
            "status": "ERROR",
            "exit_code": None,
            "error": "poc_script_not_found",
            "mode": mode,
        }

    # Hash the target app before
    app_files = list(target_dir.glob("app_*.py"))
    app_hashes = {}
    for app in app_files:
        app_hashes[app.name] = hashlib.sha256(app.read_bytes()).hexdigest()

    try:
        result = subprocess.run(
            [sys.executable, str(poc_path), mode],
            cwd=target_dir,
            capture_output=True,
            text=True,
            timeout=10,
        )
        exit_code = result.returncode
        stdout = result.stdout
        stderr = result.stderr
    except subprocess.TimeoutExpired:
        return {
            "status": "TIMEOUT",
            "exit_code": None,
            "mode": mode,
            "app_hashes_before": app_hashes,
        }
    except Exception as e:
        return {
            "status": "ERROR",
            "exit_code": None,
            "error": str(e),
            "mode": mode,
            "app_hashes_before": app_hashes,
        }

    # Hash after to prove no mutation
    app_hashes_after = {}
    for app in app_files:
        app_hashes_after[app.name] = hashlib.sha256(app.read_bytes()).hexdigest()

    receipt = {
        "kind": "poc_receipt",
        "mode": mode,
        "exit_code": exit_code,
        "stdout": stdout.strip(),
        "stderr": stderr.strip(),
        "app_hashes_before": app_hashes,
        "app_hashes_after": app_hashes_after,
        "hashes_match": app_hashes == app_hashes_after,
        "status": "SUPPORTED" if exit_code == 0 else "CONTRADICTED" if exit_code == 1 else "UNKNOWN",
        "timestamp": None,  # filled by caller if needed
    }
    return receipt


def save_receipt(receipt: dict[str, Any], out_path: Path) -> None:
    out_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
