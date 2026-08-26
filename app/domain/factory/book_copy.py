from datetime import datetime

from ..entities import Book, Book_Loan, Book_Copy

from typing import List, Iterable

class Book_Copy_Builder:

    def __init__(self, qr_code:str, book_id:str, created_at:datetime|None):
        self._id : str = None
        self._qr_code : str = qr_code
        self._book_id : str = book_id
        self._created_at : datetime = created_at
        self._borrow_history : List[Book_Loan] = []

    def with_id(self, id:str)->'Book_Copy_Builder':
        self._id = id
        return self

    def with_borrow_history(self, borrow_history:Iterable[Book_Loan])->'Book_Copy_Builder':
        self._borrow_history.extend(list(borrow_history))
        return self

    @property
    def product(self)->Book_Copy:
        return Book_Copy(
            self._id, self._qr_code, self._book_id,
            self._created_at, self._borrow_history
        )
