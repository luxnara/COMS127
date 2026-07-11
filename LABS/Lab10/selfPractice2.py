# Name: Yaren Congara
# 4-24-2026
# Lab10
# Description: Stores and searches contacts using a dictionary.
# Start Time: 9:00
# Stop Time: 10:00

def add_contact(contacts):
    name = input("Enter contact name: ").lower()
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contacts[name] = {"phone": phone,"email": email}

    print("Contact saved.")


def search_contact(contacts):
    name = input("Enter name to search: ").lower()

    if name in contacts:
        print("Name:", name.title())
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
    else:
        print("Contact not found.")


def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    if name in contacts:
        del contacts[name]
        print("Contact deleted.")
    else:
        print("Contact not found.")


def show_all_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts saved.")
    else:
        for name in contacts:
            print()
            print("Name:", name.title())
            print("Phone:", contacts[name]["phone"])
            print("Email:", contacts[name]["email"])


def show_menu():
    print()
    print("Contact Book")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all contacts")
    print("5. Quit")


def main():
    contacts = {}
    choice = ""

    while choice != "5":
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            show_all_contacts(contacts)
        elif choice == "5":
            print("Goodbye.")
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()