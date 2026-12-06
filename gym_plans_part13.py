# === Stage 13: Постраничный вывод ===
# Project: GymPlans
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Page:
    number: int
    size: int
    total_pages: Optional[int] = None

    def __post_init__(self):
        if self.size <= 0:
            raise ValueError('Размер страницы должен быть больше нуля')
        if self.number < 1:
            raise ValueError('Номер страницы должен быть больше или равен единице')
        self.total_pages = self._compute_total_pages(self.number, self.size)

    @staticmethod
    def compute_total_pages(count: int, size: int) -> int:
        if count <= 0:
            return 0
        return (count + size - 1) // size

    def has_next(self) -> bool:
        return self.total_pages is not None and self.number < self.total_pages

    def has_previous(self) -> bool:
        return self.total_pages is not None and self.number > 1

    def __repr__(self):
        return f'Page(number={self.number}, size={self.size}, total_pages={self.total_pages})'


def paginate(items: List, page: Page) -> List:
    if not items:
        return []
    start = (page.number - 1) * page.size
    end = start + page.size
    return items[start:end]


def build_page(items: List, number: int, size: int) -> Page:
    total = Page.compute_total_pages(len(items), size)
    return Page(number=number, size=size, total_pages=total)
