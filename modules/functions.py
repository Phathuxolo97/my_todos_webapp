#-------------------------------------Using a function------------------------------------------------
FILEPATH = "todos.txt"   # This is the file where todos are saved

def get_todos(filepath=FILEPATH):   # Default parameter = todos.txt
    """
    Read a text file and return the list of to-do items.
    """
    # Open the file in read mode ("r")
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()  # Read all lines and store in a list

    # Return the list of todos to where the function was called
    return todos_local


def write_todos(todos_arg, filepath=FILEPATH):
    """
    Write the list of to-do items into a text file.
    """
    # Open the file in write mode ("w")
    with open(filepath, "w") as file_write:
        file_write.writelines(todos_arg)  # Write all todos into the file
