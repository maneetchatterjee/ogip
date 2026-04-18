from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from datetime import datetime
import math


@dataclass
class CorrelationPoint:
    timestamp: datetime
    value: float


def pearson_correlation(left_values: list[float], right_values: list[float]) -> float | None:
    """Compute Pearson correlation coefficient for aligned vectors."""

    if len(left_values) != len(right_values) or len(left_values) < 2:
        return None

    left_mean = sum(left_values) / len(left_values)
    right_mean = sum(right_values) / len(right_values)

    numerator = sum((l - left_mean) * (r - right_mean) for l, r in zip(left_values, right_values, strict=True))
    left_denominator = math.sqrt(sum((l - left_mean) ** 2 for l in left_values))
    right_denominator = math.sqrt(sum((r - right_mean) ** 2 for r in right_values))

    if left_denominator == 0 or right_denominator == 0:
        return None
    return numerator / (left_denominator * right_denominator)


def rolling_pearson(
    timestamps: list[datetime],
    left_values: list[float],
    right_values: list[float],
    window_size: int,
) -> list[CorrelationPoint]:
    """Compute rolling Pearson correlation with fixed-size window."""

    if window_size < 2:
        raise ValueError("window_size must be at least 2")

    results: list[CorrelationPoint] = []
    left_window: deque[float] = deque(maxlen=window_size)
    right_window: deque[float] = deque(maxlen=window_size)

    for index, timestamp in enumerate(timestamps):
        left_window.append(left_values[index])
        right_window.append(right_values[index])

        if len(left_window) == window_size and len(right_window) == window_size:
            value = pearson_correlation(list(left_window), list(right_window))
            if value is not None:
                results.append(CorrelationPoint(timestamp=timestamp, value=value))

    return results
