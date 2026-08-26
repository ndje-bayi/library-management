from abc import ABC, abstractmethod

from ..entities import Book_Loan

class Search_Book_Algo(ABC):

    @abstractmethod
    def by_title_or_subtitle(self, title:str)->tuple[dict]|None:...

    @abstractmethod
    def by_author(self, author:str)->tuple[dict]|None:...

    @abstractmethod
    def by_publisher(self, publisher:str)->tuple[dict]|None:...

    @abstractmethod
    def by_year_published(self, year:int)->tuple[dict]|None:...

class Book_Loan_Repository(ABC):

    @abstractmethod
    def record_book_lending(self, book_loan:Book_Loan):...

    @abstractmethod
    def record_book_retrieval(self, book_loan:Book_Loan):...

