# Give the class a name
class PersonalAssistant:
  # Add an __init__ function here
  def __init__(self, todos):
    self.todos = todos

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

  def get_birthday(self, name):
    if name == "Melodie":
      return "Melodie's birthday is on March 19."
    elif name == "Isaac":
      return "Isaac's birthday is on July 8"
    elif name == "Eileen":
      return "Eileen's birthday is on November 26"
    else:
      return "Sorry, I don't know that birthday."


