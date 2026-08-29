from dataclasses import dataclass
from typing import Optional, Iterable
from datetime import datetime

@dataclass
class Book_Copy_DTO:
    qr_code : str
    book_id : str
    created_at : datetime
    id : Optional[str]
    loan_ids : Optional[Iterable[str,]]