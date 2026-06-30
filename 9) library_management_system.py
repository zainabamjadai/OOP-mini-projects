# LIBRARY MANAGEMENT SYSTEM
class Book:
    def __init__(self,title,author,available=True):
        self.title=title
        self.author=author
        self.available=available

    def __str__(self):
        status="Available" if self.available else "Issued"
        return f"{self.title} by {self.author} - {status}"

class Library:
    def __init__(self):
        self.books=[]

    def add_book(self,book):
        self.books.append(book)

    def show_books(self):
        for book in self.books:
            print(book)

    def borrow_books(self,title):
        for book in self.books:
            if book.title==title and book.available:
                book.available=False
                print(f"You borrowed {title}")
                return
        print("Book not available")

    def return_books(self,title):
        for book in self.books:
            if book.title==title and not book.available:
                book.available=True
                print(f"You returned {title}")
                return
        print("No book found")

lib=Library()
b1=Book("Harry Potter","J.K. Rowling")
b2=Book("1984","George Orwell")

lib.add_book(b1)
lib.add_book(b2)

print("--- All Books ---")
lib.show_books()

lib.borrow_books("Harry Potter")
print("--- After Borrow ---")
lib.show_books()

lib.return_books("Harry Potter")
print("--- After Return ---")
lib.show_books()
