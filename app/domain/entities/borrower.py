from dataclasses import dataclass

from datetime import date

from enum import Enum

from typing import Iterable

from . import Book_Loan, Book

class Membership(str, Enum):
    student = 'student'
    teacher = 'teacher'
    visitor = 'visitor'

@dataclass
class Borrower:
    id : str
    full_name : str
    birth_day : date
    profession : Membership
    loan_history : Iterable[Book_Loan] | None

    @property
    def books_still_having(self)->tuple[Book]:
        return tuple(book_loan for book_loan in self.loan_history if book_loan.returned_at is None)

    @property
    def total_books_borrowed(self):
        return len(self.books_still_having)

    
