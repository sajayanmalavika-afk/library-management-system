
from library import (
    add_book,
    view_books,
    search_book,
    update_book,
    delete_book,
    sort_books,
    add_student,
    view_students
)

from issue_return import (
    issue_book,
    return_book,
    view_issue_records,
    log_activity
)


def main():

    while True:

        print("\n")
        print("=" * 45)
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. View Students")
        print("7. Issue Book")
        print("8. Return Book")
        print("9. View Issue Records")
        print("10. Sort Books by Title")
        print("11. Add Student")
        print("12. Exit")

        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            delete_book()

        elif choice == "6":
            view_students()

        elif choice == "7":
            issue_book()

        elif choice == "8":
            return_book()

        elif choice == "9":
            view_issue_records()

        elif choice == "10":
            sort_books()

        elif choice == "11":
            add_student()

        elif choice == "12":
            log_activity("Library system closed")
            print("Thank you for using the Library Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
