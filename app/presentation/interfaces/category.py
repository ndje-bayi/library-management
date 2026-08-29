from abc import ABC, abstractmethod
from domain import Category

class Category_Displayer(ABC):

    @abstractmethod
    def display_one(self, category:Category):...

    @abstractmethod
    def display_many(categories:list[Category,]):...
    