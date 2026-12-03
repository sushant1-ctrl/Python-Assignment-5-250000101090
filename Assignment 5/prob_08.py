# Question 8: Write a program to create a Library class

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
        print(f"Added: {book.title} by {book.author}")
    
    def display_books(self):
        print("\nLibrary Books:")
        for book in self.books:
            status = "Available" if book.is_available else "Borrowed"
            print(f"- {book.title} by {book.author} ({status})")
    
    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and book.is_available:
                book.is_available = False
                print(f"Borrowed: {title}")
                return
        print(f"Book '{title}' is not available")

# Test library system
library = Library()
library.add_book(Book("Python Programming", "John Smith"))
library.add_book(Book("Data Science", "Jane Doe"))
library.display_books()
library.borrow_book("Python Programming")
library.display_books()
