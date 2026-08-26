from ..entities import Category, Book
from ..exceptions import Builder_Exception

from __future__ import annotations

from typing import Optional, List, Iterable

class Category_Builder:

    def __init__(self, name:str, parent_id:str|None):
        self._id: Optional[str] = None
        self._name: str = name
        self._parent_id: str = parent_id
        self._children: Optional[List[Category]] = []
        self._books: Optional[List[Book]] = []

    def with_id(self, id_: str) -> 'Category_Builder':
        self._id = id_
        return self

    def add_child(self, child: Category) -> 'Category_Builder':
        self._children.append(child)
        return self

    def with_children(self, children: Iterable[Category]) -> 'Category_Builder':
        self._children.extend(list(children))
        return self

    def add_book(self, book: Book) -> 'Category_Builder':
        self._books.append(book)
        return self

    def with_books(self, books: Iterable[Book]) -> 'Category_Builder':
        self._books.extend(list(books))
        return self

    @property
    def product(self) -> Category:
        if not self._name:
            raise Builder_Exception("Category 'name' is required to build a Category.")
        return Category(
            id=self._id,
            name=self._name,
            parent_id=self._parent_id,
            children=tuple(self._children )or None,
            books=tuple(self._books) or None,
        )
    
        