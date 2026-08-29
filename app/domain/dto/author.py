from dataclasses import dataclass
from typing import Optional

@dataclass
class Author_DTO:
    full_name : str
    id : Optional[str] = None