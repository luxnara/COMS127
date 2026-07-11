# Name: Yaren Congara
# 4-26-2026
# Lab 10
# Description: A simple library checkout system using a Book class and a menu.
# Start Time: 10:00
# Stop Time: 11:00


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            print("This book is already checked out.")
        else:
            self.checked_out = True
            print("Book checked out.")

    def return_book(self):
        if self.checked_out:
            self.checked_out = False
            print("Book returned.")
        else:
            print("This book was not checked out.")

    def display(self):
        if self.checked_out:
            status = "Checked out"
        else:
            status = "Available"

        print(self.title, "by", self.author, "-", status)


def show_menu():
    print()
    print("Library Checkout System")
    print("1. Add book")
    print("2. Show all books")
    print("3. Check out book")
    print("4. Return book")
    print("5. Quit")


def find_book(books, title):
    for book in books:
        if book.title.lower() == title.lower():
            return book

    return None


def add_book(books):
    title = input("Enter book title: ")
    author = input("Enter author: ")

    new_book = Book(title, author)
    books.append(new_book)

    print("Book added.")


def show_books(books):
    if len(books) == 0:
        print("No books in the library.")
    else:
        print()
        print("Books")
        print("-----")

        for book in books:
            book.display()


def check_out_book(books):
    title = input("Enter the title to check out: ")
    book = find_book(books, title)

    if book is None:
        print("Book not found.")
    else:
        book.check_out()


def return_book(books):
    title = input("Enter the title to return: ")
    book = find_book(books, title)

    if book is None:
        print("Book not found.")
    else:
        book.return_book()


def main():
    books = []
    choice = ""

    while choice != "5":
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_books(books)
        elif choice == "3":
            check_out_book(books)
        elif choice == "4":
            return_book(books)
        elif choice == "5":
            print("Goodbye.")
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()