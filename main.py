#imports PersonalAssistant.py file
from PersonalAssistant import PersonalAssistant
import json

# open json files
with open("todo.json", "r") as todos:
    todo_list = json.load(todos)
with open("birthdays.json","r") as birthdays:
    birthday_list = json.load(birthdays)
with open("contacts.json", "r") as contacts:
    contact_list = json.load(contacts)

# pass data to PersonalAssistant class
assistant = PersonalAssistant(todo_list, birthday_list, contact_list)

done = False
while not done:
    user_command = input(
        """
How can I help you?

    **** To-dos *****
    1: Add a to-do
    2: Remove a to-do
    3: Get to-do list
    **** Birthdays ****
    4: Get birthday
    5. Add birthday
    6: Remove birthday
    **** Contacts ****
    7: Get a Single Contact
    8: Add a Contact
    9: Delete a Contact

    Select a number or type 'Exit' or 'q' to quit: 
    
    """
    )
    # Add Todo
    if user_command == "1":
        user_input = input("Item to add to to-do list: ")
        assistant.add_todo(user_input)

    # Remove Todo
    elif user_command == "2":
        print(f"Your current todos: {assistant.get_todos()}")
        user_input = input("Item to remove from to-do list: ")
        print(f"\n {assistant.remove_todo(user_input)}")

    # Get Todos
    elif user_command == "3":
        print("\nYour to-do list")
        print(f"\n {assistant.get_todos()}")

    # Get birthday
    elif user_command == "4":
        name = input("Name of the person: ")
        print(assistant.get_birthday(name))

    # Add birthday
    elif user_command == "5":
        name = input("Name of the person: ")
        birthday = input("Person's birthday (ex: 01/01/2001): ")
        print(assistant.add_birthday(name, birthday))

    # Remove birthday
    elif user_command == "6":
        name = input("Whose birthday shall I remove? : ")
        print(assistant.remove_birthday(name))
        for birthday in birthday_list:
            print(assistant.get_birthday(birthday))      

    # Get a single contact
    elif user_command == "7":
        name = input("Name of the person: ")
        print(assistant.get_contact(name))
        
    # Add a contact
    elif user_command == "8":
        print("Adding a contact.")
        name = input("Name of the contact: ")
        position = input("Contact's job title: ")
        print(assistant.add_contact(name, position))

    # Delete a contact
    elif user_command == "9":
        print("Deleting a contact.")
        name = input("Name of the contact to delete: ")
        print(assistant.remove_contact(name))

    elif user_command.lower() == "exit" or user_command.lower() == "q":
        done = True
        print("\nGoodbye, see you soon!")
    else:
        print("\nNot a valid command.")

# Write data to JSON files
with open("todo.json", "w") as write_todos:
    json.dump(assistant.get_todos(), write_todos)
with open("birthdays.json", "w") as write_birthdays: 
    json.dump(assistant.get_birthdays(), write_birthdays)
with open("contacts.json", "w") as write_contacts:
    json.dump(assistant.get_contacts(), write_contacts)