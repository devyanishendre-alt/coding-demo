import os
import datetime

BOOKS_FILE = "books.txt"
ISSUED_FILE = "issued_books.txt"

# Utility functions
def load_books():
    books = []
    if os.path.exists(BOOKS_FILE):
        with open(BOOKS_FILE, "r") as file:
            for line in file:
                book = line.strip().split("|")
                books.append({
                    "id": book[0],
                    "title": book[1],
                    "author": book[2],
                    "quantity": int(book[3])
                })
    return books

def save_books(books):
    with open(BOOKS_FILE, "w") as file:
        for book in books:
            file.write(f"{book['id']}|{book['title']}|{book['author']}|{book['quantity']}\n")

def load_issued():
    issued = []
    if os.path.exists(ISSUED_FILE):
        with open(ISSUED_FILE, "r") as file:
            for line in file:
                data = line.strip().split("|")
                issued.append({
                    "book_id": data[0],
                    "student": data[1],
                    "date": data[2]
                })
    return issued

def save_issued(issued):
    with open(ISSUED_FILE, "w") as file:
        for i in issued:
            file.write(f"{i['book_id']}|{i['student']}|{i['date']}\n")

# Core functions
def add_book():
    books = load_books()
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    quantity = int(input("Enter Quantity: "))
    books.append({"id": book_id, "title": title, "author": author, "quantity": quantity})
    save_books(books)
    print("Book added successfully!\n")

def view_books():
    books = load_books()
    if not books:
        print("No books in library.\n")
        return
    print("\n--- All Books ---")
    for book in books:
        print(f"ID: {book['id']} | Title: {book['title']} | Author: {book['author']} | Quantity: {book['quantity']}")
    print()

def search_books():
    books = load_books()
    query = input("Enter Book Title or Author to search: ").lower()
    found = [b for b in books if query in b['title'].lower() or query in b['author'].lower()]
    if not found:
        print("No books found.\n")
        return
    print("\n--- Search Results ---")
    for book in found:
        print(f"ID: {book['id']} | Title: {book['title']} | Author: {book['author']} | Quantity: {book['quantity']}")
    print()

def issue_book():
    books = load_books()
    issued = load_issued()
    book_id = input("Enter Book ID to issue: ")
    student_name = input("Enter Student Name: ")

    for book in books:
        if book['id'] == book_id:
            if book['quantity'] > 0:
                book['quantity'] -= 1
                issued.append({
                    "book_id": book_id,
                    "student": student_name,
                    "date": str(datetime.date.today())
                })
                save_books(books)
                save_issued(issued)
                print(f"Book issued to {student_name}.\n")
            else:
                print("Sorry, this book is out of stock.\n")
            return
    print("Book ID not found.\n")

def return_book():
    books = load_books()
    issued = load_issued()
    book_id = input("Enter Book ID to return: ")
    student_name = input("Enter Student Name: ")

    for i in issued:
        if i['book_id'] == book_id and i['student'].lower() == student_name.lower():
            issued.remove(i)
            for book in books:
                if book['id'] == book_id:
                    book['quantity'] += 1
            save_books(books)
            save_issued(issued)
            print("Book returned successfully.\n")
            return
    print("No matching issued record found.\n")

def view_issued_books():
    issued = load_issued()
    if not issued:
        print("No books have been issued.\n")
        return
    print("\n--- Issued Books ---")
    for i in issued:
        print(f"Book ID: {i['book_id']} | Student: {i['student']} | Date: {i['date']}")
    print()

# Main menu
def main():
    while True:
        print("===== Library Management System =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Issued Books")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_books()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            view_issued_books()
        elif choice == "7":
            print("Exiting Library Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

main()