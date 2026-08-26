from dataclasses import dataclass
from typing import Optional, Iterable

from . import Book_DTO

@dataclass
class Category_DTO:
    id : Optional[str] = None
    name : str 
    parent : 'Category_DTO'
    children : Iterable['Category_DTO']
    books : Iterable[Book_DTO]