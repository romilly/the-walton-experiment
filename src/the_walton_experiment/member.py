from dataclasses import dataclass, field

from the_walton_experiment.book import Book


@dataclass
class Member:
    name: str
    borrowed_books: list[Book] = field(default_factory=list)
