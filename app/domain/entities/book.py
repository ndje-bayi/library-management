from dataclasses import dataclass
from datetime import datetime
from .base_entity import Simple_Base_Dataclass


@dataclass
class Book(Simple_Base_Dataclass):
    id: str | None
    title: str
    isbn: str | None
    description: str | None
    publisher: str | None
    publication_year: int | None
    category_id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None