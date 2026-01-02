import pytest

from the_walton_experiment.book import Book
from the_walton_experiment.library import Library


class TestSearchByTitle:
    def test_find_book_by_exact_title(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_title("The Hobbit")

        assert results == [book]

    def test_find_book_by_title_substring(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_title("Hobbit")

        assert results == [book]

    def test_search_is_case_insensitive(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_title("hobbit")

        assert results == [book]

    def test_search_returns_empty_when_no_match(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_title("Lord")

        assert results == []

    def test_search_requires_minimum_3_non_whitespace_characters(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        with pytest.raises(ValueError, match="at least 3"):
            library.search_by_title("Th")

    def test_search_strips_whitespace_before_length_check(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        with pytest.raises(ValueError, match="at least 3"):
            library.search_by_title("  Th  ")

    def test_search_finds_multiple_matching_books(self):
        library = Library()
        book1 = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        book2 = Book(title="The Lord of the Rings", author="J.R.R. Tolkien", isbn="978-0-261-10320-3")
        library.add_book(book1)
        library.add_book(book2)

        results = library.search_by_title("The")

        assert book1 in results
        assert book2 in results
        assert len(results) == 2


class TestSearchByAuthor:
    def test_find_book_by_author_substring(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_author("Tolkien")

        assert results == [book]

    def test_search_is_case_insensitive(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_author("tolkien")

        assert results == [book]

    def test_search_returns_empty_when_no_match(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_author("Rowling")

        assert results == []

    def test_search_requires_minimum_3_non_whitespace_characters(self):
        library = Library()

        with pytest.raises(ValueError, match="at least 3"):
            library.search_by_author("JR")

    def test_search_finds_multiple_books_by_same_author(self):
        library = Library()
        book1 = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        book2 = Book(title="The Lord of the Rings", author="J.R.R. Tolkien", isbn="978-0-261-10320-3")
        book3 = Book(title="Harry Potter", author="J.K. Rowling", isbn="978-0-7475-3269-9")
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)

        results = library.search_by_author("Tolkien")

        assert book1 in results
        assert book2 in results
        assert book3 not in results
        assert len(results) == 2


class TestSearchByISBN:
    def test_find_book_by_isbn_digits(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_isbn("978")

        assert results == [book]

    def test_search_ignores_non_digit_characters_in_query(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_isbn("978-0-261")

        assert results == [book]

    def test_search_ignores_isbn_prefix_in_query(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_isbn("ISBN 978-0-261")

        assert results == [book]

    def test_search_ignores_non_digit_characters_in_stored_isbn(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_isbn("9780261")

        assert results == [book]

    def test_search_requires_minimum_3_digits(self):
        library = Library()

        with pytest.raises(ValueError, match="at least 3"):
            library.search_by_isbn("97")

    def test_search_returns_empty_when_no_match(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_isbn("999")

        assert results == []

    def test_search_finds_book_by_partial_isbn(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)

        results = library.search_by_isbn("102954")

        assert results == [book]
