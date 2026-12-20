# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 3 | Question: 3.3
# OOP Library Management Capstone

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name, limit=3):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []
        self.fine_balance = 0
        self.limit = limit

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = []
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            raise ValueError("Invalid ISBN. Use 10 or 13 digits.")
        self.catalog.append(book)

    def search(self, keyword):
        keyword = keyword.lower()
        return [b for b in self.catalog
                if keyword in b.title.lower() or keyword in b.author.lower()]

    def issue(self, book, member):
        if not book.available:
            raise ValueError("Book is not available.")
        if len(member.borrowed_books) >= member.limit:
            raise ValueError("Member has reached the borrowing limit.")
        book.available = False
        due = date.today() + timedelta(days=Library.default_loan_days)
        member.borrowed_books.append((book, due))
        self.transactions.append(f"ISSUED: {book.title} to {member.name}; due {due}")

    def return_book(self, book, member, returned_on=None):
        returned_on = returned_on or date.today()
        for record in member.borrowed_books:
            if record[0] == book:
                due = record[1]
                late_days = max(0, (returned_on - due).days)
                fine = late_days * 5
                member.fine_balance += fine
                member.borrowed_books.remove(record)
                book.available = True
                self.transactions.append(
                    f"RETURNED: {book.title} by {member.name}; fine Rs.{fine}")
                return fine
        raise ValueError("This member has not borrowed that book.")

library = Library()
books = [
    Book("1234567890", "Python Basics", "A. Sharma"),
    Book("1234567891", "Learning OOP", "R. Verma"),
    Book("1234567892", "Data Science Intro", "K. Singh")
]
for book in books:
    library.add_book(book)

member = Member("M101", "Amit")
print("Search results for 'Python':")
for book in library.search("Python"):
    print(book.title, "-", book.author, "| Available:", book.available)

try:
    library.issue(books[0], member)
    print("\nIssued:", books[0].title)
    fine = library.return_book(books[0], member,
                               date.today() + timedelta(days=16))
    print("Returned with fine: Rs.", fine)
except ValueError as error:
    print("Library error:", error)

print("\nTransaction log:")
for transaction in library.transactions:
    print(transaction)
print("Member fine balance: Rs.", member.fine_balance)
