from dataclasses import dataclass
from typing import Iterable
from . import Book

@dataclass
class Category:
    id : str
    name : str
    parent : 'Category' | None
    children : Iterable['Category'] | None
    books : Iterable[Book] | None

    @property
    def number_of_books(self)->int:
        this = len(self.books) if self.books is not None else 0
        sub_cat = sum(cat.number_of_books for cat in self.children) if self.children is not None else 0
        return this + sub_cat

    @property
    def number_of_copies(self)->int:
        this = sum(book.number_of_copies for book in self.books) if self.books is not None else 0
        sub_cat = sum(cat.number_of_copies for cat in self.children) if self.children is not None else 0
        return this + sub_cat

    @property
    def number_of_copies_borrowed(self)->int:
        this = sum(book.number_of_copies_borrowed for book in self.books) if self.books is not None else 0
        sub_cat = sum(cat.number_of_copies_borrowed for cat in self.children) if self.children is not None else 0
        return this + sub_cat
    