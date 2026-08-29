from dataclasses import dataclass
from typing import Optional, Iterable
from datetime import date

@dataclass
class Borrower_DTO:
    id : Optional[str] = None
    full_name : str
    birth_day : date
    profession : str
    loan_history_id : Optional[Iterable[str]]
    