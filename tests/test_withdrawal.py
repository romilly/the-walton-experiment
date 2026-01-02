import pytest

from the_walton_experiment.book import Book
from the_walton_experiment.library import Library
from the_walton_experiment.member import Member


class TestBookWithdrawal:
    def test_member_can_withdraw_book(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        member = Member(name="Alice")
        library.add_member(member)

        library.withdraw_book(member, book)

        assert book in member.borrowed_books

    def test_cannot_withdraw_book_already_withdrawn(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        alice = Member(name="Alice")
        bob = Member(name="Bob")
        library.add_member(alice)
        library.add_member(bob)
        library.withdraw_book(alice, book)

        with pytest.raises(ValueError, match="not available"):
            library.withdraw_book(bob, book)

    def test_member_cannot_withdraw_same_book_twice(self):
        library = Library()
        book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        library.add_book(book)
        member = Member(name="Alice")
        library.add_member(member)
        library.withdraw_book(member, book)

        with pytest.raises(ValueError, match="not available"):
            library.withdraw_book(member, book)

    def test_member_borrowed_books_contains_withdrawn_book(self):
        library = Library()
        book1 = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")
        book2 = Book(title="The Lord of the Rings", author="J.R.R. Tolkien", isbn="978-0-261-10320-3")
        library.add_book(book1)
        library.add_book(book2)
        member = Member(name="Alice")
        library.add_member(member)

        library.withdraw_book(member, book1)

        assert book1 in member.borrowed_books
        assert book2 not in member.borrowed_books
