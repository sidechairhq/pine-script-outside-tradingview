"""Pine Script's ta.rsi in plain Python (standard library only).

Wilder smoothing (Pine's ta.rma): alpha = 1/n, seeded with the plain average of the first n values.
A bar with no value yet is None, the way Pine has na.
"""
from typing import List, Optional

Series = List[Optional[float]]


def change(x: Series) -> Series:
    """ta.change: the difference to the previous bar. The first bar has no previous bar, so it is na."""
    return [None] + [None if a is None or b is None else b - a for a, b in zip(x, x[1:])]


def rma(x: Series, n: int) -> Series:
    """ta.rma: (prev * (n - 1) + x) / n, started from the mean of the first n non-na values."""
    out: Series = [None] * len(x)
    first = next((i for i, v in enumerate(x) if v is not None), None)
    if first is None or first + n > len(x):
        return out
    end = first + n - 1
    out[end] = sum(x[first : end + 1]) / n
    for i in range(end + 1, len(x)):
        out[i] = (out[i - 1] * (n - 1) + x[i]) / n
    return out


def rsi(close: Series, n: int = 14) -> Series:
    """ta.rsi: 100 - 100 / (1 + up / down), with up and down the rma of gains and losses."""
    ch = change(close)
    up = rma([None if c is None else max(c, 0.0) for c in ch], n)
    down = rma([None if c is None else max(-c, 0.0) for c in ch], n)
    out: Series = []
    for u, d in zip(up, down):
        if u is None or d is None:
            out.append(None)
        elif d == 0:
            out.append(100.0)
        else:
            out.append(100 - 100 / (1 + u / d))
    return out


def crossover(a: Series, level: float) -> List[bool]:
    """ta.crossover(a, level): above the level now, at or below it on the previous bar."""
    return [False] + [p is not None and c is not None and c > level and p <= level for p, c in zip(a, a[1:])]
