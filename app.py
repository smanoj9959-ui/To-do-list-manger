
# Import the JSON module
import json

# Import the operating system module
import os

# Import Streamlit
import streamlit as st


# Configure the webpage
st.set_page_config(
    page_title="To-Do List Manager",
    layout="centered"
)

# Display project title
st.title("===== TO-DO LIST MANAGER =====")


# Check whether tasks.json exists
if os.path.exists("tasks.json"):

    # Open the JSON file in read mode
    with open("tasks.json", "r") as file:

        # Load saved tasks into the Python list
        tasks = json.load(file)

else:
    # Create an empty list if the file does not exist
    tasks = []


# Function to save tasks into JSON file
def save_tasks():

    with open("tasks.json", "w") as file:

        json.dump(tasks, file, indent=4)


# Convert old string tasks into dictionary format
for index in range(len(tasks)):

    if isinstance(tasks[index], str):

        tasks[index] = {
            "name": tasks[index],
            "status": "Pending"
        }

# Save tasks in the new format
save_tasks()


# Website menu
choice = st.sidebar.radio(
    "Menu",
    [
        "Add Task",
        "View Tasks",
        "Delete Task",
        "Mark Task as Completed",
        "Mark Task as Pending",
        "Search Task",
        "Exit"
    ]
)


# Option 1: Add Task
if choice == "Add Task":

    st.subheader("1. Add Task")

    task = st.text_input("Enter your task:")

    if st.button("Add"):

        task = task.strip()

        if task == "":
            st.error("Task cannot be empty!")

        elif task.lower() in [
            t["name"].lower() for t in tasks
        ]:
            st.error("Task already exists!")

        else:

            new_task = {
                "name": task,
                "status": "Pending"
            }

            tasks.append(new_task)

            save_tasks()

            st.success("Task added successfully!")


# Option 2: View Tasks
elif choice == "View Tasks":

    st.subheader("2. View Tasks")

    if len(tasks) == 0:

        st.info("No tasks available!")

    else:

        st.write("Your Tasks:")

        for index, task in enumerate(tasks, start=1):

            st.write(
                f"{index}. {task['name']} [{task['status']}]"
            )


# Option 3: Delete Task
elif choice == "Delete Task":

    st.subheader("3. Delete Task")

    if len(tasks) == 0:

        st.info("No tasks available to delete!")

    else:

        st.write("Your Tasks:")

        for index, task in enumerate(tasks, start=1):

            st.write(
                f"{index}. {task['name']} [{task['status']}]"
            )

        task_number = st.number_input(
            "Enter task number to delete:",
            min_value=1,
            max_value=len(tasks),
            step=1,
            key="delete_number"
        )

        if st.button("Delete"):

            st.session_state["to_delete"] = task_number - 1
            st.session_state["confirm"] = True

        if st.session_state.get("confirm", False):

            selected_index = st.session_state["to_delete"]

            confirm = st.radio(
                f"Are you sure you want to delete '{tasks[selected_index]['name']}'?",
                ["yes", "no"],
                key="delete_confirm"
            )

            if st.button("Confirm Delete"):

                if confirm == "yes":

                    deleted_task = tasks.pop(selected_index)

                    save_tasks()

                    st.success(
                        f"{deleted_task['name']} deleted successfully!"
                    )

                else:

                    st.info("Task deletion cancelled!")

                st.session_state["confirm"] = False


# Option 4: Mark Task as Completed
elif choice == "Mark Task as Completed":

    st.subheader("4. Mark Task as Completed")

    if len(tasks) == 0:

        st.info("No tasks available!")

    else:

        for index, task in enumerate(tasks, start=1):

            st.write(
                f"{index}. {task['name']} [{task['status']}]"
            )

        task_number = st.number_input(
            "Enter task number to mark as completed:",
            min_value=1,
            max_value=len(tasks),
            step=1,
            key="completed_number"
        )

        if st.button("Mark Completed"):

            tasks[task_number - 1]["status"] = "Completed"

            save_tasks()

            st.success("Task marked as completed!")


# Option 5: Mark Task as Pending
elif choice == "Mark Task as Pending":

    st.subheader("5. Mark Task as Pending")

    if len(tasks) == 0:

        st.info("No tasks available!")

    else:

        for index, task in enumerate(tasks, start=1):

            st.write(
                f"{index}. {task['name']} [{task['status']}]"
            )

        task_number = st.number_input(
            "Enter task number to mark as pending:",
            min_value=1,
            max_value=len(tasks),
            step=1,
            key="pending_number"
        )

        if st.button("Mark Pending"):

            tasks[task_number - 1]["status"] = "Pending"

            save_tasks()

            st.success("Task marked as pending!")


# Option 6: Search Task
elif choice == "Search Task":

    st.subheader("6. Search Task")

    if len(tasks) == 0:

        st.info("No tasks available to search!")

    else:

        search_name = st.text_input(
            "Enter task name to search:"
        )

        if st.button("Search"):

            search_name = search_name.strip()

            found_tasks = []

            for index, task in enumerate(tasks, start=1):

                if search_name.lower() in task["name"].lower():

                    found_tasks.append((index, task))

            if len(found_tasks) > 0:

                st.write("Search Results:")

                for index, task in found_tasks:

                    st.write(
                        f"{index}. {task['name']} [{task['status']}]"
                    )

            else:

                st.info("No matching tasks found!")


# Option 7: Exit
elif choice == "Exit":

    st.success("Thank you for using To-Do List Manager!")
