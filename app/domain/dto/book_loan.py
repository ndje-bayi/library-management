from dataclasses import dataclass
from typing import Optional
from datetime import datetime

from . import Book_Copy_DTO, Borrower_DTO

class Book_Loan_DTO:
    id : Optional[str] = None
    copy : Book_Copy_DTO
    borrowed_at : datetime
    returned_at : datetime
    borrowed_for_n_nber_of_days: int
    borrower : Borrower_DTO