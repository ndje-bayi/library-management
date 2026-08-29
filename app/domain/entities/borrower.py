from dataclasses import dataclass, field

from datetime import date

from enum import Enum

from typing import Iterable, Optional

from .loan_history import Book_Loan
from .book import Book

class Membership(str, Enum):
    student = 'student'
    teacher = 'teacher'
    visitor = 'visitor'

@dataclass
class Borrower:
    full_name : str
    birth_day : date
    profession : Membership
    id : Optional[str]
    loan_history : Optional[Iterable[Book_Loan]] = field(default=None, repr=False, compare=False)

    @property
    def books_still_having(self)->tuple[Book]:
        return tuple(book_loan for book_loan in self.loan_history if book_loan.returned_at is None)

    @property
    def total_books_borrowed(self):
        return len(self.books_still_having)

    
