from utils.file_handler import load_or_create
from config import BOOKS_FILE, TRANSACTIONS_FILE
from models.book import Book


# ✅ ADD SAMPLE BOOKS
def add_sample_books():
    wb = load_or_create(BOOKS_FILE, ["BookID", "Title", "Author", "TotalCopies"])
    sheet = wb.active

    if sheet.max_row > 1:
        return

    sample_books = [
        Book("B101", "Python Basics", "Guido van Rossum", 3),
        Book("B102", "Data Structures", "Mark Allen Weiss", 3),
        Book("B103", "Machine Learning", "Andrew Ng", 3),
        Book("B104", "Artificial Intelligence", "Stuart Russell", 3),
        Book("B105", "Database Systems", "Korth", 3),
        Book("B106", "Operating Systems", "Galvin", 3),
        Book("B107", "Computer Networks", "Tanenbaum", 3),
        Book("B108", "Software Engineering", "Ian Sommerville", 3),
        Book("B109", "Deep Learning", "Ian Goodfellow", 3),
        Book("B110", "C Programming", "Dennis Ritchie", 3),
        Book("B111", "Java Programming", "James Gosling", 3),
        Book("B112", "Web Development", "Jon Duckett", 3),
        Book("B113", "Cyber Security", "William Stallings", 3),
        Book("B114", "Cloud Computing", "Rajkumar Buyya", 3),
        Book("B115", "Big Data", "Viktor Mayer", 3),
        Book("B116", "Data Science", "Joel Grus", 3),
        Book("B117", "Algorithms", "CLRS", 3),
        Book("B118", "Computer Architecture", "Morris Mano", 3),
        Book("B119", "Linux Basics", "Neil Matthew", 3),
        Book("B120", "Git & GitHub", "Scott Chacon", 3)
    ]

    for book in sample_books:
        sheet.append(book.to_list())

    wb.save(BOOKS_FILE)
    print("✅ 20 Sample Books Added")


# ✅ ADD BOOK
def add_book():
    wb = load_or_create(BOOKS_FILE, ["BookID", "Title", "Author", "TotalCopies"])
    sheet = wb.active

    book_id = input("Enter Book ID: ").strip()
    title = input("Enter Title: ").strip()
    author = input("Enter Author: ").strip()

    if not book_id or not title or not author:
        print("❌ Fields cannot be empty!")
        return

    # Check duplicate
    for i, row in enumerate(sheet.iter_rows(values_only=True)):
        if i == 0:
            continue

        book = Book(*row)

        if book.book_id == book_id:
            print("❌ Book ID already exists!")
            return

    new_book = Book(book_id, title, author, 3)

    sheet.append(new_book.to_list())
    wb.save(BOOKS_FILE)

    print("✅ Book Added Successfully")


# ✅ VIEW BOOKS (ADMIN)
def view_books():
    wb_b = load_or_create(BOOKS_FILE, ["BookID", "Title", "Author", "TotalCopies"])
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])

    sheet_b = wb_b.active
    sheet_t = wb_t.active

    print("\n📚 Admin Book View:\n")

    for i, row in enumerate(sheet_b.iter_rows(values_only=True)):
        if i == 0:
            continue

        book = Book(*row)

        issued = 0
        for j, trow in enumerate(sheet_t.iter_rows(values_only=True)):
            if j == 0:
                continue
            if trow[1] == book.book_id and trow[4] == "Issued":
                issued += 1

        available = book.total - issued

        print(f"{book.book_id} | {book.title}")
        print(f"Total: {book.total} | Issued: {issued} | Available: {available}")
        print("-" * 40)


# ✅ SEARCH BOOK (ADVANCED)
def search_book():
    wb_b = load_or_create(BOOKS_FILE, ["BookID", "Title", "Author", "TotalCopies"])
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])

    sheet_b = wb_b.active
    sheet_t = wb_t.active

    print("\n1. Search All")
    print("2. Only Available Books")
    choice = input("Choose option: ").strip()

    search = input("Enter Book ID / Title / Author: ").lower()

    found = False

    for i, row in enumerate(sheet_b.iter_rows(values_only=True)):
        if i == 0:
            continue

        book = Book(*row)

        if (search in book.book_id.lower() or
            search in book.title.lower() or
            search in book.author.lower()):

            issued = 0
            for trow in sheet_t.iter_rows(values_only=True):
                if trow[1] == book.book_id and trow[4] == "Issued":
                    issued += 1

            available = book.total - issued

            if choice == "2" and available == 0:
                continue

            print(f"\n{book.book_id} | {book.title} | {book.author}")
            print(f"Available: {available}/{book.total}")

            found = True

    if not found:
        print("❌ No matching books found")


# ✅ USER VIEW
def view_books_with_count():
    wb_b = load_or_create(BOOKS_FILE, ["BookID", "Title", "Author", "TotalCopies"])
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])

    sheet_b = wb_b.active
    sheet_t = wb_t.active

    print("\n📚 Books in Library:\n")

    for i, row in enumerate(sheet_b.iter_rows(values_only=True)):
        if i == 0:
            continue

        book = Book(*row)

        issued = 0
        for trow in sheet_t.iter_rows(values_only=True):
            if trow[1] == book.book_id and trow[4] == "Issued":
                issued += 1

        available = book.total - issued

        status = f"{available}/{book.total} Available"
        if available == 0:
            status += " ❌"

        print(f"{book.book_id} | {book.title} | {status}")


#  ADMIN DASHBOARD
def admin_dashboard():
    wb_b = load_or_create(BOOKS_FILE, ["BookID", "Title", "Author", "TotalCopies"])
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])
    wb_u = load_or_create("data/users.xlsx", ["UserID", "Name", "Gmail"])

    sheet_b = wb_b.active
    sheet_t = wb_t.active
    sheet_u = wb_u.active

    total_books = sheet_b.max_row - 1
    total_users = sheet_u.max_row - 1

    issued = 0
    overdue = 0

    from datetime import datetime

    for i, row in enumerate(sheet_t.iter_rows(values_only=True)):
        if i == 0:
            continue

        if row[4] == "Issued":
            issued += 1

            return_date = datetime.strptime(row[3], "%Y-%m-%d")
            if datetime.now() > return_date:
                overdue += 1

    print("\n📊 LIBRARY DASHBOARD")
    print(f"Total Books     : {total_books}")
    print(f"Total Users     : {total_users}")
    print(f"Books Issued    : {issued}")
    print(f"Overdue Books   : {overdue}")