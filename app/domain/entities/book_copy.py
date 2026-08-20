from dataclasses import dataclass
from enum import Enum
from .base_entity import Simple_Base_Dataclass


class BookCopyStatus(str, Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"
    LOST = "lost"
    DAMAGED = "damaged"


@dataclass
class BookCopy(Simple_Base_Dataclass):
    id: str | None
    book_id: int
    accession_number: str
    status: BookCopyStatus