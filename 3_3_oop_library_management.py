"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 3
Question Number: 3.3
Title: OOP Library Management Capstone
"""

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = {}
        self.fine_balance = 0.0

class Library:
    DEFAULT_LOAN_DAYS = 14

    def __init__(self):
        self.catalog = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan period must be positive.")
        cls.DEFAULT_LOAN_DAYS = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def search(self, query):
        query = query.lower()
        return [book for book in self.catalog.values()
                if query in book.title.lower() or query in book.author.lower()]

    def issue_book(self, member, isbn):
        book = self.catalog.get(isbn)
        if book is None:
            raise ValueError("Book not found.")
        if not book.available:
            raise ValueError("Book is currently unavailable.")
        if len(member.borrowed_books) >= 3:
            raise ValueError("Borrowing limit of 3 books reached.")
        due = date.today() + timedelta(days=self.DEFAULT_LOAN_DAYS)
        book.available = False
        member.borrowed_books[isbn] = due
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}")
        return due

    def return_book(self, member, isbn):
        if isbn not in member.borrowed_books:
            raise ValueError("This book is not recorded as borrowed by the member.")
        due = member.borrowed_books.pop(isbn)
        days_late = max(0, (date.today() - due).days)
        fine = days_late * 2.0
        member.fine_balance += fine
        self.catalog[isbn].available = True
        self.transactions.append(f"{date.today()}: {member.name} returned {self.catalog[isbn].title}; fine ₹{fine:.2f}")
        return fine

def main():
    library = Library()
    sample_books = [
        Book("9780131103627", "The C Programming Language", "Kernighan and Ritchie"),
        Book("9780132350884", "Clean Code", "Robert C. Martin"),
        Book("9781491957660", "Learning Python", "Mark Lutz"),
        Book("9780134685991", "Effective Java", "Joshua Bloch"),
    ]
    for book in sample_books:
        library.add_book(book)
    member = Member("M001", "Student")

    while True:
        print("\n--- LIBRARY MENU ---")
        print("1. Search book  2. Issue book  3. Return book")
        print("4. View borrowed books  5. View transaction log  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                query = input("Enter title or author: ")
                results = library.search(query)
                for book in results:
                    print(f"{book.title} | {book.author} | ISBN: {book.isbn} | "
                          f"{'Available' if book.available else 'Issued'}")
                if not results:
                    print("No matching books.")
            elif choice == "2":
                isbn = input("Enter ISBN: ").strip()
                print("Book issued. Due date:", library.issue_book(member, isbn))
            elif choice == "3":
                isbn = input("Enter ISBN: ").strip()
                print(f"Book returned. Fine: ₹{library.return_book(member, isbn):.2f}")
            elif choice == "4":
                print(member.borrowed_books or "No books currently borrowed.")
                print("Outstanding fine: ₹", member.fine_balance)
            elif choice == "5":
                for entry in library.transactions:
                    print(entry)
            elif choice == "0":
                break
            else:
                print("Invalid menu option.")
        except ValueError as error:
            print("Library error:", error)

if __name__ == "__main__":
    main()
