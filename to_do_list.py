import streamlit as st
from list import ToDoList
from tasks import Task

if "task_list" not in st.session_state:
    st.session_state["task_list"] = []
to_do_list = ToDoList()    
to_do_list.tasks = st.session_state["task_list"]

st.title("To-Do List")
st.metric(label="Completed Tasks", value=f"{to_do_list.get_number_of_completed_tasks()} / {to_do_list.get_number_of_tasks()}", delta=None)

with st.sidebar:
    st.header("Add a Task")
    task_name = st.text_input("Task Name")

    if st.button("Add Task", type="primary"):
        if task_name:
            to_do_list.add_task(Task(name=task_name))
            st.success("Task added!")
            st.rerun()
        else:
            st.error("Please enter a task name.")
            st.rerun()

st.header("Today's to-dos:", divider="rainbow")

for idx, task in enumerate(to_do_list.tasks):
    task_col, delete_col = st.columns([0.8, 0.2])
    label = f"~~{task.name}~~" if task.completed else task.name
    checked = task_col.checkbox(label, task.completed, key=f"task_{task.id}")
    if checked and not task.completed:
        to_do_list.mark_task_completed(task)
        st.rerun()
    elif not checked and task.completed:
        to_do_list.mark_task_incomplete(task)
        st.rerun()
    if delete_col.button("Delete", key=f"delete_{task.id}"):
        # Remove the task and its associated checkbox state
        to_do_list.remove_task(idx)
        checkbox_key = f"task_{task.id}"
        if checkbox_key in st.session_state:
            del st.session_state[checkbox_key]
        st.rerun()

