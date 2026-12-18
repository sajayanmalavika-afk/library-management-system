
import json
import os

BOOK_FILE = "books.json"
STUDENT_FILE = "students.json"


# Load data from JSON files
def load_data(filename):
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            json.dump([], file)
        return []

    try:
        with open(filename, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Error: Invalid JSON file.")
        return []


# Save data into JSON files
def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


# Book-related functions
def load_books():
    return load_data(BOOK_FILE)


def save_books(books):
    save_data(BOOK_FILE, books)


def load_students():
    return load_data(STUDENT_FILE)


# Add a new book
def add_book():
    books = load_books()

    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID is required.")
        return

    if any(book["book_id"] == book_id for book in books):
        print("Book ID already exists.")
        return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()
    category = input("Enter Category: ").strip()

    if not all([title, author, category]):
        print("All fields are required.")
        return

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

    except ValueError:
        print("Please enter a valid quantity.")
        return

    book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "quantity": quantity
    }

    books.append(book)
    save_books(books)

    print("Book added successfully!")


# Display all books
def view_books():
    books = load_books()

    if not books:
        print("No books available.")
        return

    print("\n========== BOOK DETAILS ==========")

    for book in books:
        print("----------------------------------")
        print("Book ID:", book["book_id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Category:", book["category"])
        print("Available Quantity:", book["quantity"])

    print("----------------------------------")


# Search for a book
def search_book():
    books = load_books()

    search = input("Enter Book ID or Title: ").strip().lower()

    if not search:
        print("Please enter a Book ID or Title.")
        return

    found = False

    for book in books:
        if (search == book["book_id"].lower()
                or search in book["title"].lower()):

            print("\nBook Found!")
            print("Book ID:", book["book_id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Category:", book["category"])
            print("Available Quantity:", book["quantity"])

            found = True

    if not found:
        print("Book not found.")


# Update book details
def update_book():
    books = load_books()

    book_id = input("Enter Book ID to update: ").strip()

    for book in books:
        if book["book_id"] == book_id:

            print("\n1. Update Title")
            print("2. Update Author")
            print("3. Update Category")
            print("4. Update Quantity")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                value = input("Enter new title: ").strip()
                if value:
                    book["title"] = value
                else:
                    print("Title cannot be empty.")
                    return

            elif choice == "2":
                value = input("Enter new author: ").strip()
                if value:
                    book["author"] = value
                else:
                    print("Author cannot be empty.")
                    return

            elif choice == "3":
                value = input("Enter new category: ").strip()
                if value:
                    book["category"] = value
                else:
                    print("Category cannot be empty.")
                    return

            elif choice == "4":
                try:
                    quantity = int(input("Enter new quantity: "))

                    if quantity < 0:
                        print("Quantity cannot be negative.")
                        return

                    book["quantity"] = quantity

                except ValueError:
                    print("Invalid quantity.")
                    return

            else:
                print("Invalid choice.")
                return

            save_books(books)
            print("Book updated successfully!")
            return

    print("Book not found.")


# Delete a book
def delete_book():
    books = load_books()

    book_id = input("Enter Book ID to delete: ").strip()

    from issue_return import get_outstanding_count

    for book in books:
        if book["book_id"] == book_id:

            if get_outstanding_count(book_id) > 0:
                print("Cannot delete. This book is currently issued.")
                return

            books.remove(book)
            save_books(books)

            print("Book deleted successfully!")
            return

    print("Book not found.")


# Sort books alphabetically by title
def sort_books():
    books = load_books()

    if not books:
        print("No books available.")
        return

    books = sorted(books, key=lambda book: book["title"].lower())

    print("\n========== BOOKS SORTED BY TITLE ==========")

    for book in books:
        print(
            book["book_id"],
            "-",
            book["title"],
            "- Available:",
            book["quantity"]
        )


# Student-related functions

# Add a new student
def add_student():
    students = load_students()

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID is required.")
        return

    if any(student["student_id"] == student_id for student in students):
        print("Student ID already exists.")
        return

    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()
    email = input("Enter Email: ").strip()

    if not all([name, department, email]):
        print("All fields are required.")
        return

    student = {
        "student_id": student_id,
        "name": name,
        "department": department,
        "email": email
    }

    students.append(student)
    save_data(STUDENT_FILE, students)

    print("Student added successfully!")


# Display all students
def view_students():
    students = load_students()

    if not students:
        print("No student records available.")
        return

    print("\n========== STUDENT DETAILS ==========")

    for student in students:
        print("----------------------------------")
        print("Student ID:", student["student_id"])
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("Email:", student["email"])

    print("----------------------------------")
