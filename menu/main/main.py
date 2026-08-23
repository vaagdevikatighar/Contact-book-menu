from contact_manager import (
    add_contact,
    delete_contact,
    search_contact,
    display_contacts
)

from menu import display_menu


def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            delete_contact()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            display_contacts()

        elif choice == "5":
            print("\nExiting Contact Book. Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
