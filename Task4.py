from __future__ import annotations

def parse_input(user_input: str):
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command = parts[0].lower()
    args = parts[1:]
    return command, args

def add_contact(args, contacts: dict[str, str]) -> str:
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts: dict[str, str]) -> str:
    name, phone = args
    if name not in contacts:
        return "Contact not found."
    contacts[name] = phone
    return "Contact updated."

def show_phone(args, contacts: dict[str, str]) -> str:
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    return contacts[name]

def show_all(contacts: dict[str, str]) -> str:
    if not contacts:
        return "No contacts saved."
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)

def main() -> None:
    contacts: dict[str, str] = {}

    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            if len(args) != 2:
                print("Invalid command.")
                continue
            print(add_contact(args, contacts))

        elif command == "change":
            if len(args) != 2:
                print("Invalid command.")
                continue
            print(change_contact(args, contacts))

        elif command == "phone":
            if len(args) != 1:
                print("Invalid command.")
                continue
            print(show_phone(args, contacts))

        elif command == "all":
            if args:
                print("Invalid command.")
                continue
            print(show_all(contacts))

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()