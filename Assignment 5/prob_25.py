# Question 25: Write a program to demonstrate the use of __str__ and __repr__

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def __str__(self):
        # User-friendly string representation
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        # Developer-friendly string representation
        return f"Book('{self.title}', '{self.author}', {self.year})"

# Test __str__ and __repr__
book = Book("Python Programming", "John Smith", 2023)

print(f"str(book): {str(book)}")
print(f"repr(book): {repr(book)}")
print(f"Direct print: {book}")
