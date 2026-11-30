# === Stage 11: Теги ===
# Project: SleepJournal
"""SleepJournal — Этап 11: теги для сущности «ночь»."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Night:
    date: str
    duration: float
    quality: str
    wakeups: int
    tags: List[str] = field(default_factory=list)

    def add_tag(self, tag: str) -> "Night":
        normalized = tag.strip().lower()
        if normalized and normalized not in self.tags:
            self.tags.append(normalized)
        return self

    def remove_tag(self, tag: str) -> "Night":
        normalized = tag.strip().lower()
        if normalized in self.tags:
            self.tags.remove(normalized)
        return self

    def has_tag(self, tag: str) -> bool:
        return tag.strip().lower() in self.tags

    def search_tag(self, tag: str) -> List["Night"]:
        normalized = tag.strip().lower()
        return [night for night in self.__class__.all_nights() if night.has_tag(normalized)]


def all_nights() -> List[Night]:
    return list(NightRegistry.registry.values())


class NightRegistry:
    _registry: Dict[str, Night] = {}

    @classmethod
    def register(cls, night: Night) -> None:
        cls._registry[night.date] = night

    @classmethod
    def get(cls, date: str) -> Optional[Night]:
        return cls._registry.get(date)

    @classmethod
    def clear(cls) -> None:
        cls._registry.clear()
