from dataclasses import dataclass
from datetime import datetime
from ..exceptions.domain import Domain_Execption
from .base_entity import Simple_Base_Dataclass

import json

@dataclass
class Member(Simple_Base_Dataclass):
    id : str
    full_name : str
    email : str | None
    phone : str | None
    created_at : datetime

    def __post_init__(self):
        if not self.phone and not self.email:
            raise Domain_Execption('Both email and phone cannot be empty.')