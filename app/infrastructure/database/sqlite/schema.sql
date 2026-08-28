PRAGMA FOREIGN_KEY = ON;

CREATE TABLE IF NOT EXISTS category (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    parent_id TEXT,
    FOREIGN KEY (parent_id) REFERENCES category(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS book (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    subtitle TEXT,
    publisher TEXT,
    published_year INTEGER CHECK (published_year BETWEEN 1000 AND strftime('%Y', 'now')),
    category_id TEXT,
    FOREIGN KEY (category_id) REFERENCES category(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS book_copy (
    id TEXT PRIMARY KEY,
    qr_code TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    book_id TEXT NOT NULL,
    FOREIGN KEY (book_id) REFERENCES book(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS borrower (
    id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    birth_day DATE,
    profession TEXT CHECK (profession IN ('student', 'visitor', 'teacher')),
    email TEXT UNIQUE,
    phone TEXT
);

CREATE TABLE IF NOT EXISTS loan_history (
    id TEXT PRIMARY KEY,
    book_copy_id TEXT NOT NULL,
    borrower_id TEXT NOT NULL,
    borrowed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    borrowed_for_n_nber_of_days INTEGER NOT NULL,
    returned_at TIMESTAMP,
    CHECK (returned_at IS NULL OR returned_at >= borrowed_at),
    FOREIGN KEY (book_copy_id) REFERENCES book_copy(id),
    FOREIGN KEY (borrower_id) REFERENCES borrower(id)
);

CREATE INDEX idx_book_category_id ON book(category_id);
CREATE INDEX idx_book_copy_book_id ON book_copy(book_id);
CREATE INDEX idx_loan_history_book_copy_id ON loan_history(book_copy_id);
CREATE INDEX idx_loan_history_borrower_id ON loan_history(borrower_id);
CREATE INDEX idx_loan_history_active ON loan_history(borrowed_at) WHERE returned_at IS NULL;

