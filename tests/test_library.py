from the_walton_experiment.book import Book
from the_walton_experiment.library import Library


def test_library_starts_empty():
    library = Library()

    assert library.book_count() == 0


def test_add_book_to_library():
    library = Library()
    book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")

    library.add_book(book)

    assert library.book_count() == 1
