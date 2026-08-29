from dataclasses import dataclass
from typing import Optional, Iterable

@dataclass
class Category_DTO:
    name : str 
    parent_id : str
    children_ids : Iterable[str,]
    books : Optional[Iterable[str,]]
    id : Optional[str] = None
    