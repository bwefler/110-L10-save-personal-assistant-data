#imports PersonalAssistant.py file
from PersonalAssistant import PersonalAssistant
import json

# open todo.json & birthdays.json
with open("todo.json", "r") as todos:
    todo_list = json.load(todos)
with open("birthdays.json","r") as birthdays:
    birthday_list = json.load(birthdays)

# pass data to PersonalAssistant class
assistant = PersonalAssistant(todo_list, birthday_list)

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
        for birthday in birthday_list:
            print(assistant.get_birthday(birthday))
        name = input("Name of the person: ")
        print(assistant.get_birthday(name))

    # Add birthday
    elif user_command == "5":
        name = input("Name of the person: ")
        birthday = input("Person's birthday (ex: 01/01/2001): ")
        print(assistant.add_birthday(name, birthday))

    # Remove birthday
    elif user_command == "6":
        for birthday in birthday_list:
            print(assistant.get_birthday(birthday))       
        name = input("Whose birthday shall I remove? : ")
        print(assistant.remove_birthday(name))
        for birthday in birthday_list:
            print(assistant.get_birthday(birthday))       

    elif user_command.lower() == "exit" or user_command.lower() == "q":
        done = True
        print("\nGoodbye, see you soon!")
    else:
        print("\nNot a valid command.")

# ADD CODE: write data to JSON file
with open("todo.json", "w") as write_todos, open("birthdays.json", "w") as write_birthdays:
    json.dump(assistant.get_todos(), write_todos)
    json.dump(assistant.get_birthdays(), write_birthdays)
