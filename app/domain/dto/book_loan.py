from dataclasses import dataclass
from typing import Optional
from datetime import datetime

class Book_Loan_DTO:
    id : Optional[str]
    copy_id : str
    borrowed_at : datetime
    returned_at : datetime
    borrowed_for_n_nber_of_days: int
    borrower_id : str