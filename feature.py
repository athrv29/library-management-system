import mysql.connector
from datetime import date
from db_config import *

def connect():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )


def add_book():
    title = input("Enter name of the book: ")
    author = input("Enter author name: ")
    quantity = int(input("Enter quantity: "))

    db = connect()
    cursor = db.cursor()

    query = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"
    cursor.execute(query, (title, author, quantity))
    db.commit()
    db.close()

    print("Your Book is added successfully!")


def view_book():
    db = connect()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()

    print("\n--- Available Books ---")
    for row in rows:
        print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Quantity: {row[3]}")
    print()

    db.close()


def search_book():
    name = input("Enter book name to search: ")

    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM books WHERE title LIKE %s", ("%" + name + "%",))
    rows = cursor.fetchall()

    if rows:
        print("\n--- Search Results ---")
        for row in rows:
            print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Quantity: {row[3]}")
    else:
        print("No book found.")

    db.close()


def issue_book():
    student = input("Enter the name of student: ")
    book_id = int(input("Enter book ID: "))

    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT quantity FROM books WHERE book_id=%s", (book_id,))
    result = cursor.fetchone()

    if not result:
        print("Book not found.")
        return

    if result[0] <= 0:
        print("Book not available!")
        return


    cursor.execute("INSERT INTO issued_books (student_name, book_id, issue_date) VALUES (%s, %s, %s)",
                   (student, book_id, date.today()))
    cursor.execute("UPDATE books SET quantity = quantity - 1 WHERE book_id=%s", (book_id,))
    db.commit()

    print("Book issued successfully!")
    db.close()


def return_book():
    issue_id = int(input("Enter issue ID: "))

    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT book_id FROM issued_books WHERE issue_id=%s", (issue_id,))
    result = cursor.fetchone()

    if not result:
        print("Invalid Issue ID.")
        return

    book_id = result[0]

    cursor.execute("UPDATE issued_books SET return_date=%s WHERE issue_id=%s",
                   (date.today(), issue_id))
    cursor.execute("UPDATE books SET quantity = quantity + 1 WHERE book_id=%s", (book_id,))
    db.commit()

    print("Book returned successfully!")
    db.close()