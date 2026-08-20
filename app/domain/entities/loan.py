from dataclasses import dataclass
from datetime import datetime
from .base_entity import Simple_Base_Dataclass

@dataclass
class Loan(Simple_Base_Dataclass):
    id : str | None
    book_copy_id : str
    member_id : str
    borrowed_at : str
    due_at : datetime | None
    returned_at : datetime | None