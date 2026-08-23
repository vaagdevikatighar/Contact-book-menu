from contacts import contacts


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    print("\nContact added successfully!")


def delete_contact():
    name = input("Enter the name of the contact to delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print("\nContact deleted successfully!")
            return

    print("\nContact not found!")


def search_contact():
    name = input("Enter the name to search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("\nContact found!")
            print("Name  :", contact["name"])
            print("Phone :", contact["phone"])
            print("Email :", contact["email"])
            return

    print("\nContact not found!")


def display_contacts():
    if not contacts:
        print("\nNo contacts available!")
        return

    print("\n===== ALL CONTACTS =====")

    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("Name  :", contact["name"])
        print("Phone :", contact["phone"])
        print("Email :", contact["email"])
