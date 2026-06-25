import random
from models.user import User
from utils.file_handler import load_or_create
from config import USERS_FILE


def generate_user_id(existing_ids):
    while True:
        uid = "U" + str(random.randint(1000, 9999))
        if uid not in existing_ids:
            return uid


def register_user():
    wb = load_or_create(USERS_FILE, ["UserID", "Name", "Gmail"])
    sheet = wb.active

    name = input("Enter Name: ")
    gmail = input("Enter Gmail: ").lower()

    existing_ids = []

    for i, row in enumerate(sheet.iter_rows(values_only=True)):
        if i == 0:
            continue

        user = User(*row)

        if user.gmail == gmail:
            print("❌ Gmail already registered!")
            return

        existing_ids.append(user.user_id)

    user_id = generate_user_id(existing_ids)

    new_user = User(user_id, name, gmail)
    sheet.append(new_user.to_list())

    wb.save(USERS_FILE)

    print(f"✅ Registered! Your User ID: {user_id}")


def login_user():
    wb = load_or_create(USERS_FILE, ["UserID", "Name", "Gmail"])
    sheet = wb.active

    gmail = input("Enter Gmail: ").lower()
    uid = input("Enter User ID: ")

    for i, row in enumerate(sheet.iter_rows(values_only=True)):
        if i == 0:
            continue

        user = User(*row)

        if user.gmail == gmail and user.user_id == uid:
            print("✅ Login Successful")
            return uid

    print("❌ Invalid login")
    return None