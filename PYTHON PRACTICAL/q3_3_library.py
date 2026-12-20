# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 3 | Question: 3.3
# OOP Library Management Capstone
from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError(f"Invalid ISBN: {isbn}")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

    def __str__(self):
        return f"{self.isbn} | {self.title} by {self.author} [{'Available' if self.available else 'Issued'}]"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}                     # isbn -> due date
        self.fine = 0.0


class Library:
    default_loan_days = 14
    fine_per_day = 5

    def __init__(self):
        self.books, self.members, self.log = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        cls.default_loan_days = days

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def _log(self, msg):
        self.log.append(f"{date.today()} - {msg}")

    def issue(self, member_id, isbn, today=None):
        today = today or date.today()
        m, b = self.members.get(member_id), self.books.get(isbn)
        if not m:
            raise LookupError("Member not found")
        if not b:
            raise LookupError("Book not found")
        if not b.available:
            raise RuntimeError(f"'{b.title}' is currently unavailable")
        if len(m.borrowed) >= Member.MAX_BOOKS:
            raise RuntimeError(f"{m.name} reached the borrowing limit ({Member.MAX_BOOKS})")
        b.available = False
        m.borrowed[isbn] = today + timedelta(days=self.default_loan_days)
        self._log(f"ISSUED '{b.title}' to {m.name}, due {m.borrowed[isbn]}")

    def return_book(self, member_id, isbn, today=None):
        today = today or date.today()
        m, b = self.members.get(member_id), self.books.get(isbn)
        if not m or not b or isbn not in m.borrowed:
            raise LookupError("No such borrowed book for this member")
        late = (today - m.borrowed.pop(isbn)).days
        fine = max(0, late) * self.fine_per_day
        m.fine += fine
        b.available = True
        self._log(f"RETURNED '{b.title}' by {m.name}, fine Rs.{fine}")
        return fine

    def search(self, keyword):
        k = keyword.lower()
        return [b for b in self.books.values() if k in b.title.lower() or k in b.author.lower()]


def main():
    lib = Library()
    for isbn, t, a in [("9780131103627", "The C Programming Language", "Kernighan"),
                       ("9780262033848", "Introduction to Algorithms", "Cormen"),
                       ("9781491957660", "Fluent Python", "Ramalho"),
                       ("9780134685991", "Effective Java", "Bloch"),
                       ("9780201633610", "Design Patterns", "Gamma")]:
        lib.add_book(Book(isbn, t, a))
    lib.add_member(Member(1, "Anita"))
    lib.add_member(Member(2, "Vikram"))

    while True:
        print("\n1.List 2.Search 3.Issue 4.Return 5.Log 6.Set loan days 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                for b in lib.books.values(): print(" ", b)
            elif ch == "2":
                res = lib.search(input("Title/author keyword: "))
                for b in res: print(" ", b)
                if not res: print("  No matches.")
            elif ch == "3":
                lib.issue(int(input("Member ID: ")), input("ISBN: ").strip())
                print("  Book issued.")
            elif ch == "4":
                days_late = int(input("Days late (0 if on time): "))
                fine = lib.return_book(int(input("Member ID: ")), input("ISBN: ").strip(),
                                       today=date.today() + timedelta(days=lib.default_loan_days + days_late))
                print(f"  Returned. Fine: Rs.{fine}")
            elif ch == "5":
                for entry in lib.log: print(" ", entry)
            elif ch == "6":
                Library.set_loan_days(int(input("New loan days: ")))
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except (LookupError, RuntimeError, ValueError) as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
