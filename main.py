from services.user_service import register_user, login_user
from services.book_service import add_book, view_books, search_book, add_sample_books, view_books_with_count, admin_dashboard
from services.transaction_service import issue_book, overdue_books, return_book, track_user, track_book
from config import ADMIN_ID, ADMIN_PASSWORD

import os
import time
from pyfiglet import Figlet


# COLOR FUNCTION
def color(text, code):
    return f"\033[{code}m{text}\033[0m"


# GENERATE BIG TEXT (CORRECT SPELLING)
def get_big_text():
    f = Figlet(font="standard")  # You can change font
    return f.renderText("LIBRARY MANAGEMENT SYSTEM").split("\n")


#  ANIMATION (LEFT ↔ RIGHT)
def animate_big_text():
    text_lines = get_big_text()

    width = 25
    pos = 0
    direction = 1

    for _ in range(50):
        os.system('cls' if os.name == 'nt' else 'clear')

        for line in text_lines:
            print(" " * pos + color(line, "1;36"))

        time.sleep(0.05)

        pos += direction
        if pos == width or pos == 0:
            direction *= -1


#  START SCREEN
def start_screen():
    animate_big_text()

    print("\n" + "=" * 80)
    print(color("        📚 LIBRARY MANAGEMENT SYSTEM 📚", "1;33"))
    print("=" * 80)

    print("\nStarting System", end="")
    for _ in range(4):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print("\n")


# 🔥 INITIALIZE
add_sample_books()
start_screen()


# 👨‍💼 ADMIN MENU
def admin_menu():
    while True:
        print(color("\n--- ADMIN MENU ---", "1;34"))
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Track Book Users")
        print("5. Dashboard")
        print("6. Overdue Books")
        print("7. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            add_book()
        elif ch == "2":
            view_books()
        elif ch == "3":
            search_book()
        elif ch == "4":
            track_book()
        elif ch == "5":
            admin_dashboard()
        elif ch == "6":
            overdue_books()
        elif ch == "7":
            break
        else:
            print("Invalid choice")


# 👤 USER MENU
def user_menu(user_id):
    while True:
        print(color("\n--- USER MENU ---", "1;34"))
        print("1. Issue Book")
        print("2. Return Book")
        print("3. My Books")
        print("4. View Books")
        print("5. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            issue_book(user_id)
        elif ch == "2":
            return_book(user_id)
        elif ch == "3":
            track_user(user_id)
        elif ch == "4":
            view_books_with_count()
        elif ch == "5":
            break
        else:
            print("Invalid choice")


#  MAIN LOOP
while True:
    print(color("\n--- MAIN MENU ---", "1;34"))
    print("1. Register")
    print("2. Login")
    print("3. Admin Login")
    print("4. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        register_user()

    elif choice == "2":
        user_id = login_user()
        if user_id:
            user_menu(user_id)

    elif choice == "3":
        aid = input("Admin ID: ").strip()
        pwd = input("Password: ").strip()

        if aid == ADMIN_ID and pwd == ADMIN_PASSWORD:
            print(color("✅ Admin Login Successful", "1;32"))
            admin_menu()
        else:
            print(color("❌ Invalid admin credentials", "1;31"))

    elif choice == "4":
        print(color("Exiting...", "1;33"))
        break

    else:
        print("Invalid choice")