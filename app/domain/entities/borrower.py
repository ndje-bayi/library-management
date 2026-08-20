from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Iterable

from . import Book_Loan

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
