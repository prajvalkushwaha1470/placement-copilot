import json
from typing import Any


def safe_json_loads(text: str, default: Any = None) -> Any:
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return default


def clamp_score(value: Any, minimum: int = 0, maximum: int = 100) -> int:
    try:
        score = int(float(value))
    except (TypeError, ValueError):
        return minimum
    return max(minimum, min(maximum, score))
