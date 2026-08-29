from dataclasses import dataclass
from typing import Optional, Iterable
from datetime import datetime

from . import Book_Loan_DTO

@dataclass
class Book_Copy_DTO:
    id : Optional[str]
    qr_code : str
    book_id : str
    created_at : datetime
    loan_ids : Optional[Iterable[str,]]