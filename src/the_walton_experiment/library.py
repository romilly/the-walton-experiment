from the_walton_experiment.book import Book
from the_walton_experiment.member import Member


class Library:
    def __init__(self):
        self._books: list[Book] = []
        self._members: list[Member] = []
        self._total_copies: dict[Book, int] = {}
        self._borrowed_count: dict[Book, int] = {}

    def add_book(self, book: Book, copies: int = 1) -> None:
        if book not in self._books:
            self._books.append(book)
            self._total_copies[book] = 0
            self._borrowed_count[book] = 0
        self._total_copies[book] += copies

    def book_count(self) -> int:
        return len(self._books)

    def copy_count(self, book: Book) -> int:
        return self._total_copies.get(book, 0)

    def available_copies(self, book: Book) -> int:
        return self._total_copies.get(book, 0) - self._borrowed_count.get(book, 0)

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

    def member_count(self) -> int:
        return len(self._members)

    def add_member(self, member: Member) -> None:
        if member in self._members:
            raise ValueError(f"{member.name} is already a member")
        self._members.append(member)

    def find_member_by_name(self, name: str) -> Member | None:
        for member in self._members:
            if member.name == name:
                return member
        return None

    def remove_member(self, member: Member) -> None:
        if member not in self._members:
            raise ValueError(f"{member.name} is not a member")
        self._members.remove(member)

    def withdraw_book(self, member: Member, book: Book) -> None:
        if self.available_copies(book) <= 0:
            raise ValueError(f"{book.title} is not available")
        self._borrowed_count[book] = self._borrowed_count.get(book, 0) + 1
        member.borrowed_books.append(book)

    def return_book(self, member: Member, book: Book) -> None:
        if book not in member.borrowed_books:
            raise ValueError(f"{member.name} did not borrow {book.title}")
        member.borrowed_books.remove(book)
        self._borrowed_count[book] -= 1
