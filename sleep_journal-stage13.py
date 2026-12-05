# === Stage 13: Постраничный вывод ===
# Project: SleepJournal
from typing import List, Optional, Dict, Any


class Pagination:
    def __init__(self, total: int, page_size: int = 10, page: int = 1):
        self.total = max(total, 0)
        self.page_size = max(page_size, 1)
        self.page = max(page, 1)

    @property
    def total_pages(self) -> int:
        return (self.total + self.page_size - 1) // self.page_size

    def is_valid(self) -> bool:
        return self.total_pages > 0 and self.page <= self.total_pages

    def build(self, nights: List[Dict[str, Any]]) -> Dict[str, Any]:
        start = (self.page - 1) * self.page_size
        end = start + self.page_size
        page_data = nights[start:end]
        return {
            "page": self.page,
            "page_size": self.page_size,
            "total": self.total,
            "total_pages": self.total_pages,
            "has_previous": self.page > 1,
            "has_next": self.page < self.total_pages,
            "previous_page": self.page - 1 if self.has_previous else None,
            "next_page": self.page + 1 if self.has_next else None,
            "items": page_data,
        }


def paginate(nights: List[Dict[str, Any]], page: int = 1, page_size: int = 10) -> Dict[str, Any]:
    pagination = Pagination(len(nights), page_size, page)
    return pagination.build(nights)


def parse_page_params(page: Any, page_size: Any) -> Dict[str, Any]:
    try:
        page = int(page)
        page_size = int(page_size)
    except (TypeError, ValueError):
        page, page_size = 1, 10
    return {"page": page, "page_size": page_size}
