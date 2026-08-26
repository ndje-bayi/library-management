from dataclasses import dataclass, field
from typing import Iterable, Optional

from . import Author_DTO, Category_DTO, Book_Copy_DTO

@dataclass
class Book_DTO:

    id : Optional[str] = None
    authors : Iterable[Author_DTO] = field(repr=False, compare=False)
    title : str
    subtitle : str
    publisher : str
    published_year : int
    category : Category_DTO
    copies : Iterable[Book_Copy_DTO]
