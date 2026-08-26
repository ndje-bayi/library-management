from abc import ABC, abstractmethod

class Library_Repository(ABC):

    @abstractmethod
    def list_categories(self)->tuple[dict]:...

    @abstractmethod
    def list_books(self)->tuple[dict]:...

    @abstractmethod
    def list_book_copies(self)->tuple[dict]:...

    @abstractmethod
    def list_book_loans(self)->tuple[dict]:...

    @abstractmethod
    def list_borrowers(self)->tuple[dict]:...
    
    