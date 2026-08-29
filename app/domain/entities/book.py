from dataclasses import dataclass, field

from typing import Iterable, Optional

from .copy import Book_Copy
from .author import Author

@dataclass
class Book:
    title : str
    subtitle : str
    publisher : str
    published_year : int
    category_id : str
    authors : Iterable[Author] = field(repr=False, compare=False)
    id : Optional[str] = None
    copies : Optional[Iterable[Book_Copy]] = field(default=None, repr=False, compare=False)

    @property
    def number_of_copies(self)->int:
        return len(self.copies) if self.copies is not None else 0

    @property
    def number_of_copies_borrowed(self)->int:
        if self.copies is None: return 0
        return len(book_copy for book_copy in self.copies if book_copy.is_borrowed)

    @property
    def number_of_copies_available(self)->int:
        if self.copies is None : return 0
        return len(book_copy for book_copy in self.copies if book_copy.is_avalable)

    
    
    