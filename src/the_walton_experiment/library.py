from the_walton_experiment.book import Book


class Library:
    def __init__(self):
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def book_count(self) -> int:
        return len(self._books)
