from dataclasses import dataclass
from typing import Iterable, Optional

@dataclass
class Book_DTO:

    title : str
    subtitle : str
    publisher : str
    published_year : int
    category_id : str
    id : Optional[str]
    authors_id : Optional[Iterable[str,]]
    copies : Optional[Iterable[str,]]
