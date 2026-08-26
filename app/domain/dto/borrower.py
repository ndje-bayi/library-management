from dataclasses import dataclass
from typing import Optional, Iterable
from datetime import date

from . import Book_Loan_DTO

@dataclass
class Borrower_DTO:
    id : Optional[str] = None
    full_name : str
    birth_day : date
    profession : str
    loan_history : Iterable[Book_Loan_DTO]