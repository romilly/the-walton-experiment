import pytest

from the_walton_experiment.book import Book
from the_walton_experiment.library import Library
from the_walton_experiment.member import Member


class TestMultipleCopies:
    def test_add_multiple_copies_to_library(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")

        library.add_book(book, copies=3)

        assert library.copy_count(book) == 3

    def test_library_knows_total_copies_of_book(self):
        library = Library()
        hobbit = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        lotr = Book(title="The Lord of the Rings", author="J.R.R. Tolkien", isbn="978-0-261-10320-3")

        library.add_book(hobbit, copies=2)
        library.add_book(lotr, copies=5)

        assert library.copy_count(hobbit) == 2
        assert library.copy_count(lotr) == 5

    def test_withdraw_reduces_available_copies(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book, copies=3)
        member = Member(name="Alice")
        library.add_member(member)

        library.withdraw_book(member, book)

        assert library.available_copies(book) == 2

    def test_multiple_members_can_withdraw_same_book_if_copies_available(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book, copies=2)
        alice = Member(name="Alice")
        bob = Member(name="Bob")
        library.add_member(alice)
        library.add_member(bob)

        library.withdraw_book(alice, book)
        library.withdraw_book(bob, book)

        assert book in alice.borrowed_books
        assert book in bob.borrowed_books
        assert library.available_copies(book) == 0

    def test_cannot_withdraw_when_no_copies_available(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book, copies=1)
        alice = Member(name="Alice")
        bob = Member(name="Bob")
        library.add_member(alice)
        library.add_member(bob)
        library.withdraw_book(alice, book)

        with pytest.raises(ValueError, match="not available"):
            library.withdraw_book(bob, book)

    def test_return_increases_available_copies(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book, copies=2)
        alice = Member(name="Alice")
        library.add_member(alice)
        library.withdraw_book(alice, book)

        library.return_book(alice, book)

        assert library.available_copies(book) == 2

    def test_add_more_copies_to_existing_book(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")

        library.add_book(book, copies=2)
        library.add_book(book, copies=3)

        assert library.copy_count(book) == 5
