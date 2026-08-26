from ..entities import Category, Book, Author, Book_Copy
from ..exceptions import Builder_Exception

from __future__ import annotations

from typing import Optional, List, Iterable

class Book_Builder:

    def __init__(self, authors:Iterable[Author], title:str, publisher:str, published_year:int, category_id:str):
        self._id : Optional[str] = None
        self._authors : List[Author] = list(authors)
        self._title : str = title
        self._subtitle : str = None
        self._publisher : str = publisher
        self._published_year : int = published_year
        self._category_id : str = category_id
        self._copies : Optional[List[Book_Copy]] = []

    def with_id(self, id:str)->'Book_Builder':
        self._id = id
        return self

    def with_subtitle(self, subtitle:str)->'Book_Builder':
        self._subtitle = subtitle
        return self

    def with_copies(self, copies:Iterable[Book_Copy])->'Book_Builder':
        self._copies.extend(list(copies))
        return self

    @property
    def product(self)->Book:
        if len(self._authors):
            return Book(
                self._id, self._authors, self,self._title,
                self._publisher, self._published_year,
                self._category_id, self._copies
            )
        raise Builder_Exception('At least one author is required to build a book')

    