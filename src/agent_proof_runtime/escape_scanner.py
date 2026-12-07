"""Deterministic escape scanner for path traversal candidates.
Independent of agents. Looks for os.path.join involving a parameter without clear code-level sanitization.
Comments are ignored for sanitization check.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any


JOIN_PATTERN = re.compile(
    r'os\.path\.join\s*\(([^)]+)\)',
    re.MULTILINE
)

# Code-level sanitization only (not comments)
SANITIZE_CODE = [
    re.compile(r'Path\s*\([^)]+\)\.name'),
    re.compile(r'os\.path\.basename\s*\('),
    re.compile(r'os\.path\.realpath\s*\('),
    re.compile(r'\.is_relative_to\s*\('),
    re.compile(r'safe_name\s*='),
]


def _strip_comments(code: str) -> str:
    # Simple comment strip for analysis
    return re.sub(r'#.*', '', code)


def scan_file(path: Path) -> list[dict[str, Any]]:
    try:
        content = path.read_text(encoding="utf-8")
    except Exception:
        return []

    stripped = _strip_comments(content)
    candidates = []
    for match in JOIN_PATTERN.finditer(content):
        line_num = content[:match.start()].count("\n") + 1
        args = match.group(1)
        if re.search(r'\b(name|filename|path|user_input|param)\b', args, re.IGNORECASE):
            # Check nearby in stripped (code only)
            start = max(0, match.start()-200)
            end = match.end()+200
            context_code = stripped[start:end]
            has_sanitize = any(p.search(context_code) for p in SANITIZE_CODE)
            candidates.append({
                "file": path.name,
                "line": line_num,
                "match": match.group(0).strip(),
                "args": args.strip(),
                "has_code_sanitize": has_sanitize,
                "severity": "HIGH" if not has_sanitize else "INFO",
                "kind": "path_traversal_candidate",
                "independent": True,
            })
    return candidates


def scan_directory(target_dir: Path, pattern: str = "app_*.py") -> list[dict[str, Any]]:
    results = []
    for pyfile in sorted(target_dir.glob(pattern)):
        results.extend(scan_file(pyfile))
    return results
