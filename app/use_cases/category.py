from .. import Library_Repository, Category
        
class List_Categories:

    def __init__(self, repository:Library_Repository):
        self._repository = repository

    def execute(self)->list[Category]|None:
        return self._repository.list_categories() or None    
                