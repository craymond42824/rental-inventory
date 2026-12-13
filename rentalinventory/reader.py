import json
from pathlib import Path

def read_json(path: Path) -> list[dict[str, str, str, str, int, float, str, str]]:
    with path.open(encoding="utf-8", newline="") as source:
        return list(json.load(source))