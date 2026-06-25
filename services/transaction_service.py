from utils.file_handler import load_or_create
from config import TRANSACTIONS_FILE, RETURN_DAYS, BOOKS_FILE, USERS_FILE
from models.transaction import Transaction
from models.book import Book
from datetime import datetime, timedelta


#  ISSUE BOOK
def issue_book(user_id):
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])
    wb_b = load_or_create(BOOKS_FILE,
        ["BookID", "Title", "Author", "TotalCopies"])

    sheet_t = wb_t.active
    sheet_b = wb_b.active

    book_id = input("Enter Book ID: ").strip()

    book_obj = None

    #  Find book using model
    for i, row in enumerate(sheet_b.iter_rows(values_only=True)):
        if i == 0:
            continue

        book = Book(*row)

        if book.book_id == book_id:
            book_obj = book
            break

    if not book_obj:
        print("❌ Book not found")
        return

    # 🔢 Count issued copies
    issued_count = 0
    for i, row in enumerate(sheet_t.iter_rows(values_only=True)):
        if i == 0:
            continue

        txn = Transaction(*row)

        if txn.book_id == book_id and txn.status == "Issued":
            issued_count += 1

    if issued_count >= book_obj.total:
        print("❌ Sorry, all copies are issued!")
        return

    # ❌ Check unpaid fine
    for row in sheet_t.iter_rows(values_only=True):
        txn = Transaction(*row)

        if txn.user_id == user_id and txn.status == "Issued":
            return_dt = datetime.strptime(txn.return_date, "%Y-%m-%d")

            if datetime.now() > return_dt:
                print("❌ Cannot issue book. Pending fine exists!")
                return

    # ✅ Issue
    issue_date = datetime.now()
    return_date = issue_date + timedelta(days=RETURN_DAYS)

    new_txn = Transaction(
        user_id,
        book_id,
        issue_date.strftime("%Y-%m-%d"),
        return_date.strftime("%Y-%m-%d"),
        "Issued"
    )

    sheet_t.append(new_txn.to_list())
    wb_t.save(TRANSACTIONS_FILE)

    print("✅ Book Issued Successfully")


# ✅ RETURN BOOK
def return_book(user_id):
    from config import FINE_PER_DAY

    wb = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])
    sheet = wb.active

    book_id = input("Enter Book ID: ").strip()

    for row in sheet.iter_rows():
        txn = Transaction(
            row[0].value,
            row[1].value,
            row[2].value,
            row[3].value,
            row[4].value
        )

        if txn.user_id == user_id and txn.book_id == book_id and txn.status == "Issued":

            return_dt = datetime.strptime(txn.return_date, "%Y-%m-%d")
            today = datetime.now()

            late_days = (today - return_dt).days
            fine = 0

            if late_days > 0:
                fine = late_days * FINE_PER_DAY
                print(f"❌ Late by {late_days} days")
                print(f"💰 Fine: ₹{fine}")
            else:
                print("✅ Returned on time")

            row[4].value = "Returned"
            wb.save(TRANSACTIONS_FILE)

            print("📚 Book Returned")
            return

    print("❌ Record not found")


#  TRACK USER BOOKS
def track_user(user_id):
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])
    wb_b = load_or_create(BOOKS_FILE,
        ["BookID", "Title", "Author", "TotalCopies"])

    sheet_t = wb_t.active
    sheet_b = wb_b.active

    # map book id → title
    book_map = {}
    for i, row in enumerate(sheet_b.iter_rows(values_only=True)):
        if i == 0:
            continue
        book = Book(*row)
        book_map[book.book_id] = book.title

    print("\n📚 Your Issued Books:\n")

    found = False

    for i, row in enumerate(sheet_t.iter_rows(values_only=True)):
        if i == 0:
            continue

        txn = Transaction(*row)

        if txn.user_id == user_id and txn.status == "Issued":
            found = True

            return_dt = datetime.strptime(txn.return_date, "%Y-%m-%d")
            days_left = (return_dt - datetime.now()).days

            if days_left < 0:
                fine = abs(days_left) * 5
                status = f"Overdue | ₹{fine}"
            else:
                status = f"{days_left} days left"

            print(f"{txn.book_id} | {book_map.get(txn.book_id)} | {status} ")

    if not found:
        print("No books issued")


# ✅ TRACK BOOK USERS
def track_book():
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])
    wb_b = load_or_create(BOOKS_FILE,
        ["BookID", "Title", "Author", "TotalCopies"])
    wb_u = load_or_create(USERS_FILE,
        ["UserID", "Name", "Gmail"])

    sheet_t = wb_t.active
    sheet_b = wb_b.active
    sheet_u = wb_u.active

    search = input("Enter Book ID or Title: ").lower()

    book_id = None
    book_title = None

    for i, row in enumerate(sheet_b.iter_rows(values_only=True)):
        if i == 0:
            continue

        book = Book(*row)

        if search in book.book_id.lower() or search in book.title.lower():
            book_id = book.book_id
            book_title = book.title
            break

    if not book_id:
        print("❌ Book not found")
        return

    user_map = {}
    for i, row in enumerate(sheet_u.iter_rows(values_only=True)):
        if i == 0:
            continue
        user_map[row[0]] = row[1]

    users = []

    for i, row in enumerate(sheet_t.iter_rows(values_only=True)):
        if i == 0:
            continue

        txn = Transaction(*row)

        if txn.book_id == book_id and txn.status == "Issued":
            users.append(txn.user_id)

    print(f"\n📚 Book: {book_title}\n")

    if not users:
        print("No users have this book")
        return

    for uid in users:
        print(f"{uid} | {user_map.get(uid)}")

    print(f"\nTotal Users: {len(users)}")


# ✅ OVERDUE BOOKS
def overdue_books():
    wb_t = load_or_create(TRANSACTIONS_FILE,
        ["UserID", "BookID", "IssueDate", "ReturnDate", "Status"])
    wb_u = load_or_create(USERS_FILE,
        ["UserID", "Name", "Gmail"])

    sheet_t = wb_t.active
    sheet_u = wb_u.active

    user_map = {row[0]: row[1] for i, row in enumerate(sheet_u.iter_rows(values_only=True)) if i != 0}

    print("\n⏳ OVERDUE BOOKS:\n")

    found = False

    for i, row in enumerate(sheet_t.iter_rows(values_only=True)):
        if i == 0:
            continue

        txn = Transaction(*row)

        if txn.status == "Issued":
            return_dt = datetime.strptime(txn.return_date, "%Y-%m-%d")

            if datetime.now() > return_dt:
                late_days = (datetime.now() - return_dt).days
                fine = late_days * 5

                print(f"{txn.user_id} ({user_map.get(txn.user_id)})")
                print(f"{txn.book_id} | Late: {late_days} days | ₹{fine}")
                print("-" * 30)

                found = True

    if not found:
        print("No overdue books")