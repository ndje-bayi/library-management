from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class Book:
    id: Optional[str]
    title: str
    isbn: Optional[str]
    description: Optional[str]
    publisher: Optional[str]
    publication_year: Optional[int]
    category_id: str
    category_name: str
    author_ids: list[str]
    author_names: list[str]
    created_at: datetime
    updated_at: datetime

@dataclass(frozen=True)
class Search_Books:
    query: Optional[str] = None
    title: Optional[str] = None
    author: Optional[str] = None
    category_id: Optional[str] = None
    isbn: Optional[str] = None
    status: Optional[str] = None
    page: int = 1
    per_page: int = 20