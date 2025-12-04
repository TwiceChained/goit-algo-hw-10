from adress_book import AddressBook, Record
from views import ConsoleView
import pickle


COMMANDS_HELP = {
    "hello": "Greet the user",
    "add": "Add a new contact or phone",
    "change": "Change existing phone",
    "phone": "Show phones of a contact",
    "all": "Show all contacts",
    "add-birthday": "Add birthday to contact",
    "show-birthday": "Show birthday of contact",
    "birthdays": "Show upcoming birthdays",
    "help": "Show this help message",
    "exit/close": "Exit the application",
}


def save_data(book, filename = "addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename = "addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()  # Повернення нової адресної книги, якщо файл не знайдено



def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e)
        except (KeyError, AttributeError):
            return "Contact not found."
        except IndexError:
            if func.__name__ == "add_contact":
                return "Give me name and phone please."
            if func.__name__ == "add_birthday":
                return "Give me name and birthday (DD.MM.YYYY)."
            if func.__name__ in ("show_birthday", "show_phone"):
                return "Enter user name."
            return "Not enough arguments."
    return inner




def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    name, old_p, new_p, *_ = args
    rec = book.find(name)
    rec.edit_phone(old_p, new_p)   # якщо контакта нема — зловимо AttributeError
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    name, *_ = args
    rec = book.find(name)
    nums = ", ".join(p.value for p in rec.phones) or "No phones."
    return nums


@input_error
def show_all(args, book: AddressBook):
    return list(book.data.values())


@input_error
def hello(args, book: AddressBook):
    return "How can I help you?"


@input_error
def add_birthday(args, book):
    name, bday, *_ = args
    rec = book.find(name)
    rec.add_birthday(bday)  # якщо rec=None → AttributeError → "Contact not found."
    return "Birthday set."


@input_error
def show_birthday(args, book):
    name, *_ = args
    rec = book.find(name)                      # якщо None → AttributeError далі
    return rec.birthday.value if rec.birthday else "No birthday set."



@input_error
def birthdays(args, book):
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No birthdays in the next 7 days."
    return "\n".join(f"{it['birthday']} — {it['name']}" for it in upcoming)



def main():

    book = load_data()
    view = ConsoleView()
    view.show_message("Welcome to the assistant bot!")

    try:
        while True:
            user_input = input("Enter a command: ").strip()
            if not user_input:
                continue
            command, *args = parse_input(user_input)

            if command in ["close", "exit"]:
                view.show_message("Good bye!")
                break

            elif command == "hello":
                result = hello(args, book)
                view.show_message(result) 

            elif command == "add":
                result = add_contact(args, book)
                view.show_message(result)

            elif command == "change":
                result = change_contact(args, book)
                view.show_message(result)

            elif command == "phone":
                result = show_phone(args, book)
                view.show_message(result)

            elif command == "all":
                records = show_all(args, book)
                if not records:
                    view.show_message("No contacts found.")
                else:
                    view.show_contacts(records)

            elif command == "add-birthday":
                result = add_birthday(args, book)
                view.show_message(result)

            elif command == "show-birthday":
                result = show_birthday(args, book)
                view.show_message(result)

            elif command == "birthdays":
                result = birthdays(args, book) 
                view.show_message(result)

            elif command == "help":
                view.show_help(COMMANDS_HELP)

            else:
                view.show_message("Invalid command.")

    finally:
        save_data(book)



if __name__ == "__main__":
    main()