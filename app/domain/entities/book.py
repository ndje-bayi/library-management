from dataclasses import dataclass

from typing import Iterable

from . import Book_Copy, Author, Category

@dataclass
class Book:
    id : str
    authors : Iterable[Author]
    title : str
    subtitle : str
    publisher : str
    published_year : int
    category : Category
    copies : Iterable[Book_Copy] | None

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

    
    
    