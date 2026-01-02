import pytest

from the_walton_experiment.book import Book
from the_walton_experiment.library import Library
from the_walton_experiment.member import Member


class TestBookReturn:
    def test_member_can_return_book(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        member = Member(name="Alice")
        library.add_member(member)
        library.withdraw_book(member, book)

        library.return_book(member, book)

        assert book not in member.borrowed_books

    def test_cannot_return_book_not_borrowed_by_member(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        alice = Member(name="Alice")
        bob = Member(name="Bob")
        library.add_member(alice)
        library.add_member(bob)
        library.withdraw_book(alice, book)

        with pytest.raises(ValueError, match="did not borrow"):
            library.return_book(bob, book)

    def test_cannot_return_same_book_twice(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        member = Member(name="Alice")
        library.add_member(member)
        library.withdraw_book(member, book)
        library.return_book(member, book)

        with pytest.raises(ValueError, match="did not borrow"):
            library.return_book(member, book)

    def test_returned_book_becomes_available(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        alice = Member(name="Alice")
        bob = Member(name="Bob")
        library.add_member(alice)
        library.add_member(bob)
        library.withdraw_book(alice, book)
        library.return_book(alice, book)

        library.withdraw_book(bob, book)

        assert book in bob.borrowed_books
