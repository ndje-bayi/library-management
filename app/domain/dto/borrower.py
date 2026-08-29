from dataclasses import dataclass
from typing import Optional, Iterable
from datetime import date

@dataclass
class Borrower_DTO:
    full_name : str
    birth_day : date
    profession : str
    loan_history_id : Optional[Iterable[str]]
    id : Optional[str] = None
    