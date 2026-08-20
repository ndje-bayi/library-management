from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class Category:
    id: int
    name: str
    parent_id: Optional[int]


@dataclass
class CategoryTree:
    id: int
    name: str
    parent_id: Optional[int]
    children: list["CategoryTree"] = field(
        default_factory=list
    )


@dataclass(frozen=True)
class CategoryStatisticsDTO:
    category : Category
    total_copies: int
    available_copies: int
    borrowed_copies: int
    lost_copies: int
    damaged_copies: int