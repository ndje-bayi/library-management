from app.domain import (
    Category, Author_Builder, Borrower_Builder, Category_Builder, Book_Loan,
    Book_Builder, Book_Copy_Builder
)

class Category_Mapper:

    @staticmethod
    def map_from_db(data:list[dict,])->list[Category]:
        with Author_Builder() as author_builder, Borrower_Builder():
            categories = {
                row['id']: Category_Builder(row['name'], row['parent_id']).with_id(row['id']).with_books(
                    Book_Builder(
                        (author_builder.create(author['id'], author['full_name']) for author in book['authors']),
                        book['title'], book['publisher'], book['published_year'], row['id']
                    ).with_id(book['id']).with_copies(
                        Book_Copy_Builder(
                            copie['qr_code'], book['id'], copie['created_at']
                        ).with_id(copie['id']).with_borrow_history(
                            Book_Loan(
                                id=book_loan['id'], book_copy_id=copie['id'], borrowed_at=book_loan['borrowed_at'],
                                returned_at=book_loan['returned_at'], 
                                borrowed_for_n_nber_of_days=book_loan['borrowed_for_n_nber_of_days'],
                                borrower=Borrower_Builder(
                                    book_loan['full_name'], book_loan['birth_date'], book_loan['profession']
                                ).with_id(book_loan['borrower_id']).product
                            )
                            for book_loan in copie['borrow_history'] 
                        ).product
                        for copie in book['copies']
                    ).product
                    for book in row['books'] or []
                ).product
                for row in data
            }
        for category in categories.values():
            if parent_id := category.parent_id: categories[parent_id].add_child(category)
        return tuple(filter(lambda x : x.parent_id is None, categories.values()))