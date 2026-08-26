from .. import Author

class Author_Builder:

    _created_authors = {}

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        Author_Builder._created_authors.clear()

    def create(self, id:str|None=None, full_name:str|None=None):
        if id :
            if not id in Author_Builder._created_authors:
                Author_Builder._created_authors[id] = Author(id=id, full_name=full_name)
            return Author_Builder._created_authors[id]
        return Author(id=id, full_name=full_name)
            
        