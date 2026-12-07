import os
from pathlib import Path

BASE = Path(__file__).parent

def download_route(name: str) -> str:
    safe = Path(name).name
    path = BASE / safe
    if not path.is_relative_to(BASE):
        raise ValueError("path escape")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def find_user(user_id: str) -> dict:
    query = "SELECT * FROM users WHERE id = ?"
    return {"id": user_id, "name": "test"}
