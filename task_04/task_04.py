"""

Четверте завдання

Доробіть консольного бота помічника з попереднього домашнього завдання та додайте обробку помилок за допомогою механізму декораторів.

Вимоги до завдання:

1 - Всі помилки введення користувача повинні оброблятися за допомогою декоратора input_error. Цей декоратор відповідає за
 повернення користувачеві повідомлень типу "Enter user name", "Give me name and phone please" тощо.
2 - Декоратор input_error повинен обробляти винятки KeyError, ValueError та IndexError, що виникають у функціях-обробниках (handlers). 
Коли відбувається виняток декоратор повинен повертати відповідь користувачеві. Виконання програми при цьому не припиняється.

Рекомендації для виконання:

Як приклад, додамо декоратор input_error з обробкою помилки ValueError:

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."

    return inner


    
Обгорнемо декоратором функцію add_contact нашого бота, щоб почати обробляти помилку ValueError.

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


Вам потрібно застосувати цей декоратор до інших функцій-обробників команд, а також розширити сам декоратор обробкою винятків 
інших типів (KeyError, IndexError) із відповідними повідомленнями.    
    

 Критерії оцінювання:

1 - Наявність декоратора input_error, який обробляє помилки введення користувача для всіх команд.
2 - Обробка помилок типу KeyError, ValueError, IndexError у функціях за допомогою декоратора input_error.
3 - Декоратор input_error успішно застосовано до кожної відповідної функції обробника, і він повертає зрозумілі 
    користувачеві повідомлення про помилки.
4 - Коректна реакція бота на різні команди та обробка помилок введення без завершення програми.  


Приклад використання:

При запуску скрипту діалог з ботом повинен бути схожим на цей.

Enter a command: add
Enter the argument for the command
Enter a command: add Bob
Enter the argument for the command
Enter a command: add Jime 0501234356
Contact added.
Enter a command: phone
Enter the argument for the command
Enter a command: all
Jime: 0501234356 
Enter a command:

"""


def input_error(func):
    """
    A decorator for handling user input errors.
    It catches KeyError, ValueError, and IndexError exceptions
    and returns appropriate messages.
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Contact not found."
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter the argument for the command."
    return inner


def parse_input(user_input):
    """
    Reads the user input string and extracts the command and its arguments.
    """
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args


@input_error
def add_contact(args, contacts):

    """
    Adds a new contact to the contacts dictionary.
    """
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):

    """
    Replaces the phone number for an existing contact
    in the contacts dictionary.
    """

    name, new_phone = args
    if name not in contacts:
        raise KeyError(name)
    contacts[name] = new_phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    """
    Shows the phone number for the specified contact.
    """
    name = args[0]
    return f"Phone number for {name}: {contacts[name]}"


@input_error
def show_all_contacts(contacts):
    """
    Shows all saved contacts with their phone numbers.
    """
    if contacts:
        return "\n".join(
            f"{name}: {phone}" for name, phone in contacts.items())
    return "No contacts found."


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        try:
            user_input = input("Enter a command: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGood bye!")
            break
        if not user_input.strip():
            print("Please enter a command.")
            continue
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all_contacts(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
