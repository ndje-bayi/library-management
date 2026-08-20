

class Add_Book_Service:

    def __init__(self, book_repository, category_repository):
        self.book_repository = book_repository
        self.category_repository = category_repository

    def execute(self, book):
        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise ValueError("Category does not exist")

        book = Book(
            id=None,
            title=title,
            isbn=isbn,
            description=description,
            publisher=publisher,
            publication_year=publication_year,
            category_id=category_id,
        )

        return self.book_repository.add(book)