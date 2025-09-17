CONTACTS_FILE = "contacts.txt"

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    with open(CONTACTS_FILE, "a") as file:
        file.write(f"Name: {name}\n")
        file.write(f"Phone: {phone}\n")
        file.write(f"Email: {email}\n")
        file.write("-" * 26 + "\n")

    print("Contact added successfully!\n")


def view_contacts():
    try:
        with open(CONTACTS_FILE, "r") as file:
            content = file.read()
            if content.strip() == "":
                print("No contacts found.\n")
            else:
                print("\n--- All Contacts ---")
                print(content)
    except FileNotFoundError:
        print("No contacts found. File does not exist.\n")


def search_contact():
    keyword = input("Enter name or keyword to search: ").lower()

    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = file.read().split("--------------------------\n")
            found = False
            for contact in contacts:
                if keyword in contact.lower():
                    print("\n--- Contact Found ---")
                    print(contact)
                    found = True
            if not found:
                print("No matching contact found.\n")
    except FileNotFoundError:
        print("No contacts found. File does not exist.\n")


def main():
    while True:
        print("===== Contact Book =====")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
