from the_walton_experiment.book import Book


def test_book_has_title_author_and_isbn():
    book = Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0-261-10295-4")

    assert book.title == "The Hobbit"
    assert book.author == "J.R.R. Tolkien"
    assert book.isbn == "978-0-261-10295-4"
