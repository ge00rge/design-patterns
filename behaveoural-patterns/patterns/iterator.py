# Ex:

# Imagine you have a collection of items, like a list of books in a box.
# The iterator design pattern provides a standard way for you to go
# through each book in that box, one by one, without needing to know how
# the books are actually stored inside the box.

#  It's like having a designated person whose job is just to hand you the books
#  from the box in sequence. You don't need to rummage through the box yourself
#  or know if they are stacked, piled, or organized in any specific way.
#  You just ask the person for the "next" book until there are no more.


class BookCollection:
    """Represents a collection of books."""
    def __init__(self):
        self.books = ["The Lord of the Rings", "Pride and Prejudice", "To Kill a Mockingbird", "1984"]

    def add_book(self, book):
        self.books.append(book)

    def create_iterator(self):
        """Returns an iterator for this collection."""
        return BookIterator(self.books)



class BookIterator:
    """Provides sequential access to the books in the collection."""
    def __init__(self, books):
        self._books = books
        self._index = 0

    def next_book(self):
        """Returns the next book in the collection."""
        if self._index < len(self._books):
            book = self._books[self._index]
            self._index += 1
            return book
        else:
            return None

    def has_next_book(self):
        """Checks if there are more books to iterate over."""
        return self._index < len(self._books)



# Using the iterator
if __name__ == "__main__":
    library = BookCollection()
    book_iterator = library.create_iterator()

    print("Iterating through the books:")
    while book_iterator.has_next_book():
        book = book_iterator.next_book()
        print(f"- {book}")

    print("\nTrying to get a book after the end:")
    last_book = book_iterator.next_book()
    if last_book is None:
        print("No more books.")