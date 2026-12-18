class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.author == other.author


book1 = Book("The Hobbit", "J.R.R. Tolkien")
book2 = Book("The Hobbit", "J.R.R. Tolkien")
book3 = Book("The Silmarillion", "J.R.R. Tolkien")

print(book1)
print(book1 == book2)
print(book1 == book3)
