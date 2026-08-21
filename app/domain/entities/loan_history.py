from dataclasses import dataclass
from datetime import datetime, timedelta
from . import Book_Copy, Borrower
from ..exceptions import Entity_Exception

@dataclass
class Book_Loan:

    id : str
    copy : Book_Copy
    borrowed_at : datetime
    returned_at : datetime | None
    borrowed_for_n_nber_of_days : int
    borrower : Borrower

    def __pos_init__(self):
        if self.returned_at and (self.returned_at > self.borrowed_at):
            raise Entity_Exception('The return date cannot preceed the borrowed date')

    @property
    def return_date_overdue(self)->bool:
        deadline = self.borrowed_at + timedelta(days=self.borrowed_for_n_nber_of_days)
        if self.returned_at:
            return deadline <= self.returned_at
        return deadline  < datetime.now()

    @property
    def should_return_at(self):
        return self.borrowed_at + timedelta(days=self.borrowed_for_n_nber_of_days)

    