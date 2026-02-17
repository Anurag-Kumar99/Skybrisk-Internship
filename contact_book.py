import os

FILE_NAME = "contacts.txt"


def add_contact():
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    if not name or not phone:
        print(" Name and Phone are mandatory!")
        return

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("Contact added successfully!")


def view_contacts():
    if not os.path.exists(FILE_NAME):
        print("No contacts found.")
        return

    print("\nContact List:")
    print("-" * 40)

    with open(FILE_NAME, "r") as file:
        for line in file:
            name, phone, email = line.strip().split(",")
            print(f"Name : {name}")
            print(f"Phone: {phone}")
            print(f"Email: {email}")
            print("-" * 40)


def search_contact():
    if not os.path.exists(FILE_NAME):
        print("No contacts found.")
        return

    keyword = input("Enter Name or Phone to search: ").strip().lower()
    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:
            name, phone, email = line.strip().split(",")

            if keyword in name.lower() or keyword in phone:
                print("\n🔍 Contact Found:")
                print(f"Name : {name}")
                print(f"Phone: {phone}")
                print(f"Email: {email}")
                found = True

    if not found:
        print(" No matching contact found.")


def main():
    while True:
        print("\n Contact Book")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print(" Exiting Contact Book. Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.")


if __name__ == "__main__":
    main()
