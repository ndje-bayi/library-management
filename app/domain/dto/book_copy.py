from dataclasses import dataclass
from typing import Optional, Iterable
from datetime import datetime

from . import Book_DTO, Book_Loan_DTO

@dataclass
class Book_Copy_DTO:
    id : Optional[str] = None
    qr_code : str
    book : Book_DTO
    created_at : datetime
    borrow_history : Iterable[Book_Loan_DTO]