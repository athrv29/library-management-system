from login_register import login, register
from feature import add_book, view_book, search_book, issue_book, return_book

def main_menu():
    print("\n======Welcome to Library Management System ======")
    print("1. Add New Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")
    return input("Enter  choice: ")


def start():
    print("\n--- Login / Register ---")
    print("1. Login")
    print("2. Register")
    c = input("Enter choice: ")

    if c == "2":
        register()

    if not login():
        print("Login now.")
        return

    while True:
        choice = main_menu()

        if choice == "1":
            add_book()
        elif choice == "2":
            view_book()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Exit")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    start()