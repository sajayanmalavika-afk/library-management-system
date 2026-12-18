
import csv
import os
from datetime import date, timedelta, datetime

from library import load_books, save_books, load_students

CSV_FILE = "issue_records.csv"
LOG_FILE = "library_log.txt"

FIELDNAMES = [
    "issue_id",
    "student_id",
    "student_name",
    "book_id",
    "book_title",
    "issue_date",
    "due_date",
    "return_date",
    "fine",
    "status"
]


def log_activity(message):
    with open(LOG_FILE, "a") as file:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{time} - {message}\n")


def read_records():
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, "r", newline="") as file:
        return list(csv.DictReader(file))


def save_records(records):
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(records)


def get_outstanding_count(book_id):
    records = read_records()

    return sum(
        1 for record in records
        if record["book_id"] == book_id
        and record["status"] == "Issued"
    )


def issue_book():
    books = load_books()
    students = load_students()
    records = read_records()

    student_id = input("Enter Student ID: ").strip()
    student = next(
        (s for s in students if s["student_id"] == student_id),
        None
    )

    if student is None:
        print("Student not found.")
        return

    book_id = input("Enter Book ID: ").strip()
    book = next(
        (b for b in books if b["book_id"] == book_id),
        None
    )

    if book is None:
        print("Book not found.")
        return

    if int(book["quantity"]) <= 0:
        print("This book is currently unavailable.")
        return

    # Prevent the same student from issuing the same book twice
    already_issued = any(
        r["student_id"] == student_id
        and r["book_id"] == book_id
        and r["status"] == "Issued"
        for r in records
    )

    if already_issued:
        print("This student has already issued this book.")
        return

    issue_date = date.today()
    due_date = issue_date + timedelta(days=14)

    issue_number = 1

    if records:
        issue_number = max(
            int(record["issue_id"][1:])
            for record in records
        ) + 1

    issue_id = f"I{issue_number:03d}"

    record = {
        "issue_id": issue_id,
        "student_id": student["student_id"],
        "student_name": student["name"],
        "book_id": book["book_id"],
        "book_title": book["title"],
        "issue_date": issue_date.isoformat(),
        "due_date": due_date.isoformat(),
        "return_date": "",
        "fine": "0",
        "status": "Issued"
    }

    records.append(record)
    save_records(records)

    book["quantity"] = int(book["quantity"]) - 1
    save_books(books)

    log_activity(
        f"Book {book_id} issued to student {student_id}"
    )

    print("\nBook issued successfully!")
    print("Issue ID:", issue_id)
    print("Student:", student["name"])
    print("Book:", book["title"])
    print("Issue Date:", issue_date)
    print("Due Date:", due_date)


def return_book():
    records = read_records()

    issue_id = input("Enter Issue ID: ").strip()

    for record in records:

        if (record["issue_id"] == issue_id
                and record["status"] == "Issued"):

            today = date.today()
            due_date = date.fromisoformat(record["due_date"])

            late_days = max((today - due_date).days, 0)
            fine = late_days * 2

            record["return_date"] = today.isoformat()
            record["fine"] = str(fine)
            record["status"] = "Returned"

            save_records(records)

            books = load_books()

            for book in books:
                if book["book_id"] == record["book_id"]:
                    book["quantity"] = int(book["quantity"]) + 1
                    break

            save_books(books)

            log_activity(
                f"Book {record['book_id']} returned by "
                f"student {record['student_id']}"
            )

            print("\nBook returned successfully!")
            print("Book:", record["book_title"])
            print("Late Days:", late_days)
            print("Fine: Rs.", fine)

            return

    print("Active issue record not found.")


def view_issue_records():
    records = read_records()

    if not records:
        print("No issue records available.")
        return

    print("\n========== ISSUE RECORDS ==========")

    for record in records:
        print("----------------------------------")
        print("Issue ID:", record["issue_id"])
        print("Student:", record["student_name"])
        print("Book:", record["book_title"])
        print("Issue Date:", record["issue_date"])
        print("Due Date:", record["due_date"])
        print("Return Date:", record["return_date"] or "Not returned")
        print("Fine: Rs.", record["fine"])
        print("Status:", record["status"])

    print("----------------------------------")
