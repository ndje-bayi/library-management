from dataclasses import dataclass, field
from datetime import datetime
from typing import Iterable

from . import Borrower, Book_Loan

@dataclass
class Book_Copy:
    id : str
    qr_code : str
    book_id : str
    created_at : datetime
    borrow_history : Iterable[Book_Loan] = field(repr=False, compare=False)

    @property
    def is_borrowed(self)->bool:
        if self.borrow_history is not None:
            last_loan : Book_Loan = self.borrow_history[-1]
            return bool(last_loan.returned_at)
        return False

    @property
    def is_avalable(self)->bool:
        return not self.is_borrowed

    @property
    def who_borrowed(self)->tuple[Borrower]:
        return tuple(loan.borrower for loan in self.borrow_history)
