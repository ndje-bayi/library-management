from dataclasses import dataclass, field
from typing import Iterable, Optional
from .book import Book

@dataclass
class Category:
    name: str
    parent_id: str
    id: Optional[str] = None
    books: Optional[Iterable[Book]] = None
    children: Optional[Iterable['Category']] = field(default=None, repr=False, compare=False)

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

    def add_child(self, child:'Category'):
        if self.children is None:
            self.children = [child]
        self.children.append(child)

    @property
    def __hash__(self):
        return hash(self.id)