from dataclasses import dataclass
from typing import Optional

@dataclass
class Author_DTO:
    id : Optional[str] = None
    full_name : str