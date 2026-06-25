
# 📚 Library Management System (Python Console Project)

## 📌 Project Description
This is a **menu-driven console-based Library Management System** developed using **Core Python**.  
The system allows users and administrators to manage books, issue/return operations, and track availability.

---

## 🎯 Features

### 👤 User Features
- User Registration (Name + Gmail → Auto-generated User ID)
- Login using Gmail & User ID
- View Available Books
- Issue Book (with return date)
- Return Book (with fine calculation)
- View Issued Books (with days left / overdue status)

### 👨‍💼 Admin Features
- Admin Login
- Add New Books
- View All Books with Availability
- Search Book (by ID / Name / Author)
- Track Users who issued a book
- Dashboard (summary)
- View Overdue Books

---

## 🧠 Concepts Used

- ✅ Core Python
- ✅ Functions & Modular Programming
- ✅ OOP Concepts
- ✅ File Handling
- ✅ Exception Handling
- ✅ Collections (list, dictionary)
- ✅ Excel Handling using openpyxl

---

## 🗂️ Project Structure

```

library-system-mngt/
│
├── main.py
├── config.py
│
├── services/
│   ├── user_service.py
│   ├── book_service.py
│   ├── transaction_service.py
│
├── utils/
│   ├── file_handler.py
│
├── data/
│   ├── users.xlsx
│   ├── books.xlsx
│   ├── transactions.xlsx
│
└── README.md

```
---

## ⚙️ Installation & Setup

### 1️⃣ Install Python
Make sure Python is installed:
```

python --version

```

### 2️⃣ Install Required Libraries
```

pip install openpyxl pyfiglet

```

---

## ▶️ Run Project

```

python main.py

```

---

## 🖥️ Sample Output

```

📚 LIBRARY MANAGEMENT SYSTEM

--- MAIN MENU ---

1. Register
2. Login
3. Admin Login
4. Exit

```

---

## 📊 Data Storage

All data is stored in Excel files:

- `users.xlsx` → User Details
- `books.xlsx` → Book Records
- `transactions.xlsx` → Issue/Return Records

---

## ⚠️ Validations Implemented

- ❌ Duplicate Gmail not allowed
- ❌ Invalid User ID
- ❌ Book not available (if all copies issued)
- ❌ Cannot issue book if fine pending
- ❌ Empty input validation

---

## 🔥 Advanced Features

- 📅 Return Date Calculation
- 💰 Fine Calculation for Late Return
- 📊 Book Availability Tracking
- 🔍 Search with multiple filters
- 📚 Preloaded 20 Books

---

## 🎨 UI Features

- Animated startup screen
- Colored console output
- Big ASCII title (Library Management System)

---

## 🧑‍💻 Author

**Rahul Nayak**

---

## 📌 Future Enhancements

- GUI Version (Tkinter)
- Database Integration (MySQL)
- Barcode Scanner
- Email Notification for due date

---

## 📜 License

This project is for educational purposes.
```

---

