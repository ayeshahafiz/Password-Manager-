import json
import os
import getpass

FILE_NAME = "passwords.json"
MASTER_PASSWORD = "Hi!@321"


def load_passwords():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_passwords(all_passwords):
    with open(FILE_NAME, "w") as file:
        json.dump(all_passwords, file, indent=4)


def login():
    print("\n====== PASSWORD MANAGER LOGIN ======")

    attempts = 3

    while attempts > 0:
        entered_password = getpass.getpass("Enter master password: ")

        if entered_password == MASTER_PASSWORD:
            print("Access granted!\n")
            return True
        else:
            attempts -= 1
            print(f"Wrong password. {attempts} attempts left.")

    print("Too many failed attempts.")
    return False


def add_password(all_passwords):
    website = input("Enter Website: ")
    username = input("Enter Username: ")
    password = getpass.getpass("Enter Password: ")

    new_password = {
        "website": website,
        "username": username,
        "password": password
    }

    all_passwords.append(new_password)
    save_passwords(all_passwords)

    print("Password added.\n")


def view_passwords(all_passwords):
    if not all_passwords:
        print("Passwords not found.\n")
        return

    print("\nSaved Passwords:\n")

    for entry in all_passwords:
        print(f"Website: {entry['website']}")
        print(f"Username: {entry['username']}")
        print(f"Password: {entry['password']}")
        print("-" * 30)


def search_password(all_passwords):
    website = input("Enter website to search: ")

    found = False

    for entry in all_passwords:
        if entry["website"].lower() == website.lower():
            print("\nPassword Found:")
            print(f"Website: {entry['website']}")
            print(f"Username: {entry['username']}")
            print(f"Password: {entry['password']}\n")

            found = True
            break

    if not found:
        print("No password found.\n")


def delete_password(all_passwords):
    website = input("Enter website to delete: ")

    for entry in all_passwords:
        if entry["website"].lower() == website.lower():
            all_passwords.remove(entry)
            save_passwords(all_passwords)

            print("Password deleted successfully!\n")
            return

    print("Website not found.\n")


def main_menu():
    if not login():
        return

    all_passwords = load_passwords()

    while True:
        print("====== Welcome to the Password Manager ======")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Password")
        print("4. Delete Password")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_password(all_passwords)

        elif choice == "2":
            view_passwords(all_passwords)

        elif choice == "3":
            search_password(all_passwords)

        elif choice == "4":
            delete_password(all_passwords)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main_menu()
