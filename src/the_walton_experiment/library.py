from the_walton_experiment.book import Book


class Library:
    def __init__(self):
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def book_count(self) -> int:
        return len(self._books)

    def search_by_title(self, query: str) -> list[Book]:
        stripped = query.replace(" ", "")
        if len(stripped) < 3:
            raise ValueError("Search query must contain at least 3 non-whitespace characters")
        query_lower = query.strip().lower()
        return [book for book in self._books if query_lower in book.title.lower()]

    def search_by_author(self, query: str) -> list[Book]:
        stripped = query.replace(" ", "")
        if len(stripped) < 3:
            raise ValueError("Search query must contain at least 3 non-whitespace characters")
        query_lower = query.strip().lower()
        return [book for book in self._books if query_lower in book.author.lower()]

    def search_by_isbn(self, query: str) -> list[Book]:
        normalized = query.upper().replace("ISBN", "")
        digits_only = "".join(c for c in normalized if c.isdigit())
        if len(digits_only) < 3:
            raise ValueError("Search query must contain at least 3 digits")
        return [
            book for book in self._books
            if digits_only in "".join(c for c in book.isbn if c.isdigit())
        ]
