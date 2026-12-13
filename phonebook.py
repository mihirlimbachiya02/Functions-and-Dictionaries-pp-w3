contacts = {}


def valid_number(number):
    """A valid number has exactly 10 digits."""
    return number.isdigit() and len(number) == 10


def add_contact(name, number):
    name = name.strip().title()
    if not name:
        return "Error: name cannot be empty."
    if not valid_number(number):
        return "Error: number must be exactly 10 digits."
    if name in contacts:
        return f"Error: {name} already exists. Use update instead."
    contacts[name] = number
    return f"Added {name}: {number}"


def search_contact(name):
    name = name.strip().title()
    number = contacts.get(name)
    if number is None:
        return f"{name} not found."
    return f"{name}: {number}"


def update_contact(name, number):
    name = name.strip().title()
    if name not in contacts:
        return f"{name} not found."
    if not valid_number(number):
        return "Error: number must be exactly 10 digits."
    contacts[name] = number
    return f"Updated {name}: {number}"


def delete_contact(name):
    name = name.strip().title()
    if contacts.pop(name, None) is None:
        return f"{name} not found."
    return f"Deleted {name}."


def main():
    while True:
        print("\n1.Add  2.Search  3.Update  4.Delete  5.Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            print(add_contact(input("Name: "), input("Number: ").strip()))
        elif choice == "2":
            print(search_contact(input("Name: ")))
        elif choice == "3":
            print(update_contact(input("Name: "), input("New number: ").strip()))
        elif choice == "4":
            print(delete_contact(input("Name: ")))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
