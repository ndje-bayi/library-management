from dataclasses import dataclass
from .base_entity import Simple_Base_Dataclass


@dataclass
class Category(Simple_Base_Dataclass):
    id: str | None
    name: str
    parent_id: int | None