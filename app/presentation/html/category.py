from os import path
from domain import Category

class Object_Displayer:

    def __init__(self):
        file_dir = path.dirname(path.abspath(__file__))
        self._template_path = path.join(file_dir, 'templates')

    @staticmethod
    def display_one(category:Category):
        pass

    @staticmethod
    def display_many(categories:list[Category,]):
        pass

    def __init__(self, category:Category|list[Category,]|None=None):
        self._data = category