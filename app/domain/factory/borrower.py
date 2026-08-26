from app.domain.dto import borrower

from ..entities import Borrower, Membership, Book_Loan

from typing import List, Iterable

from datetime import date

class Borrower_Builder:

    _borrower_created = {}

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        Borrower_Builder._borrower_created.clear()

    def __init__(self, full_name:str, birth_date:date, profession:Membership):
        self._id : str = None
        self._full_name : str = full_name
        self._birth_day : date = birth_date
        self._profession : Membership = profession
        self._loan_history : List[Book_Loan] = []

    def with_id(self, id:str)->'Borrower_Builder':
        self._id = id
        return self

    def with_loan_history(self, loans:Iterable[Book_Loan]):
        self._loan_history.extend(list(Book_Loan))
        return self

    @property
    def product(self)->Borrower:
        if self._id:
            if self._id not in Borrower_Builder._borrower_created:
                Borrower_Builder._borrower_created[self._id] = Borrower(
                    self._id,
                    self._full_name,
                    self._birth_day,
                    self._profession,
                    self._loan_history or None
                )
            return Borrower_Builder._borrower_created[self._id]
        return Borrower(
            self._id,
            self._full_name,
            self._birth_day,
            self._profession,
            self._loan_history or None
        )