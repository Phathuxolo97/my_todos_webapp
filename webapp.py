import streamlit as st
from modules import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"      # Get value from textbox
    todos.append(todo)
    functions.write_todos(todos)



st.title("My Todo App")
st.subheader("This is my todo app.")
st.write("This app is to increase your productivity")

#st.checkbox("Buy grocery")
#st.session_state = { "new_tod": ""} looks like dictionary type get update with value entered to textbox

for todo in todos:
    st.checkbox(todo)

st.text_input("Enter the todo: " ,placeholder="Add new todo.....",
              on_change=add_todo , key="new_todo") # on_change is callback function

