# Give the class a name
class PersonalAssistant:
  # Add an __init__ function here
  def __init__(self, todos, birthdays, contacts):
    self.todos = todos
    self.birthdays = birthdays
    self.contacts = contacts

  def add_todo(self, new_item):
    self.todos.append(new_item)
    
  def remove_todo(self, todo_item):
    if todo_item in self.todos:
      # Get the todo_item index in list
      index = self.todos.index(todo_item)
      # pop the index for todo_item in todos list
      self.todos.pop(index)
    else:
      print("Todo is not in list.")

  # Complete the get_contact function code
  def get_contact(self, name):
    if name in self.contacts:
      return self.contacts[name]
    else:
      return "There's no contact with that name"

  def get_todos(self):
    return self.todos

  def get_birthdays(self):
    return self.birthdays
  
  def get_birthday(self, name):
    if name in self.birthdays:
      return f"{name}'s birthday is on {self.birthdays[name]}." 
    else:
      return "Could not find birthday."

  def get_contacts(self):
    return self.contacts
  
  def add_birthday(self, name, date):
    if name in self.birthdays:
      return "Already have birthday for that person."
    else:
      self.birthdays[name] = date
      return "Birthday was successfully added."

  def remove_birthday(self, name):
    if name in self.birthdays:
      self.birthdays.pop(name)
      return "Birthday has been removed."
    else:
      return "Could not remove birthday."
    
  def add_contact(self, name, position):
    if name in self.contacts:
      return "Contact already exists."
    else:
      self.contacts[name] = position
      return "Contact successfully added."
    
  def remove_contact(self, name): 
    if name in self.contacts:
      self.contacts.pop(name)
      return "Contact has been removed."
    else:
      return "Could not remove contact."
    