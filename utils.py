"""utils.py - helper functions"""

from typing import Tuple

def float_or_raise(s: str) -> float:
    try:
        return float(s)
    except Exception:
        raise ValueError(f"Invalid number: {s}")

def int_or_raise(s: str) -> int:
    try:
        return int(float(s))
    except Exception:
        raise ValueError(f"Invalid integer: {s}")

def pretty_number(n: float) -> str:
    if abs(n - round(n)) < 1e-9:
        return f"{int(round(n)):,}"
    return f"{n:,.3f}"
