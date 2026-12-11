# === Stage 15: Слияние записей ===
# Project: SleepJournal
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class FieldMergeStrategy(Enum):
    FIRST = "first"
    LAST = "last"
    MAX = "max"
    MIN = "min"
    AVERAGE = "average"


@dataclass
class Night:
    date: str
    duration: float
    quality: int
    wakeups: int

    def as_dict(self) -> dict[str, Any]:
        return {
            "date": self.date,
            "duration": self.duration,
            "quality": self.quality,
            "wakeups": self.wakeups,
        }


@dataclass
class MergedNight:
    date: str
    duration: float
    quality: int
    wakeups: int


def _apply_numeric(
    strategy: FieldMergeStrategy, a: float, b: float
) -> float:
    if strategy == FieldMergeStrategy.FIRST:
        return a
    if strategy == FieldMergeStrategy.LAST:
        return b
    if strategy == FieldMergeStrategy.MAX:
        return max(a, b)
    if strategy == FieldMergeStrategy.MIN:
        return min(a, b)
    return round((a + b) / 2, 2)


def merge_nights(
    first: Night,
    second: Night,
    *,
    date_strategy: FieldMergeStrategy = FieldMergeStrategy.LAST,
    duration_strategy: FieldMergeStrategy = FieldMergeStrategy.AVERAGE,
    quality_strategy: FieldMergeStrategy = FieldMergeStrategy.AVERAGE,
    wakeups_strategy: FieldMergeStrategy = FieldMergeStrategy.MAX,
) -> MergedNight:
    date = (second.date if date_strategy == FieldMergeStrategy.LAST
            else first.date) if date_strategy == FieldMergeStrategy.FIRST else second.date

    duration = _apply_numeric(duration_strategy, first.duration, second.duration)
    quality = int(_apply_numeric(quality_strategy, first.quality, second.quality))
    wakeups = int(_apply_numeric(wakeups_strategy, first.wakeups, second.wakeups))

    return MergedNight(
        date=date,
        duration=duration,
        quality=quality,
        wakeups=wakeups,
    )


def merge_nights_from_dicts(
    first: dict[str, Any],
    second: dict[str, Any],
    **strategies: FieldMergeStrategy,
) -> MergedNight:
    first_night = Night(
        date=first["date"],
        duration=float(first["duration"]),
        quality=int(first["quality"]),
        wakeups=int(first["wakeups"]),
    )
    second_night = Night(
        date=second["date"],
        duration=float(second["duration"]),
        quality=int(second["quality"]),
        wakeups=int(second["wakeups"]),
    )
    return merge_nights(first_night, second_night, **strategies)
