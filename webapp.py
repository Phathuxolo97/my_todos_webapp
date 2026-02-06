import streamlit as st
from modules import functions

todos = functions.get_todos()

def add_todo():
    new_todo = st.session_state["new_todo"] + "\n"      # Get value from textbox
    todos.append(new_todo)
    functions.write_todos(todos)



st.title("My Todo App")
st.subheader("This is my todo app.")
st.write("This app is to increase your productivity")

#st.checkbox("Buy grocery")
#st.session_state = { "new_tod": ""} looks like dictionary type get update with value entered to textbox

for index , item in enumerate(todos):
   check_todo = st.checkbox(item, key= item ) # use item as key to show all the items. False if not clicked
   if check_todo:
       todos.pop(index) # introduce pop because we dont have the value when clicked only true
       functions.write_todos(todos)
       del st.session_state[item]  # delete todo from the session_state
       st.rerun()  # Its needed by checkbox

st.text_input("Enter the todo: " ,placeholder="Add new todo.....",
              on_change=add_todo , key="new_todo") # on_change is callback function

