# token: Randall-Graida-1234

def get_valid_index(prompt, max_index):
    """Prompts for a list index and validates it is within range."""
    while True:
        user_input = input(prompt)
        if user_input.isdigit():
            value = int(user_input)
            if 1 <= value <= max_index:
                return value - 1  # Convert 1-based to 0-based index
            else:
                print(f"Please enter a number between 1 and {max_index}.")
        else:
            print("Invalid input. Please enter a number.")

def add_task(tasks):
    """Adds a new task to the list with validation for non-empty input."""
    while True:
        text = input("Enter task description: ").strip()
        if text:
            tasks.append([text, False]) # [Description, Is_Done]
            print("Task added.")
            break
        else:
            print("Task description cannot be empty.")

def view_tasks(tasks):
    """Displays all tasks with their status and summary counts."""
    print("\n--- To-Do List ---")
    if not tasks:
        print("No tasks yet.")
        return

    pending_count = 0
    for i, task in enumerate(tasks):
        status = "[x]" if task[1] else "[ ]"
        if not task[1]:
            pending_count += 1
        print(f"{i + 1}. {status} {task[0]}")
    
    print(f"\nTotal: {len(tasks)}, Pending: {pending_count}")

def mark_done(tasks):
    """Marks a selected task as completed."""
    if not tasks:
        print("No tasks to mark.")
        return
    
    view_tasks(tasks)
    index = get_valid_index("Enter number to mark done: ", len(tasks))
    tasks[index][1] = True
    print("Task marked as done.")

def remove_task(tasks):
    """Removes a selected task from the list."""
    if not tasks:
        print("No tasks to remove.")
        return

    view_tasks(tasks)
    index = get_valid_index("Enter number to remove: ", len(tasks))
    removed = tasks.pop(index)
    print(f"Removed task: {removed[0]}")

def main():
    """Main menu loop for the To-Do List application."""
    tasks = []
    
    while True:
        print("\n--- Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Done")
        print("4. Remove Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            remove_task(tasks)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

# --- Test Cases ---
# Test Case 1:
# Input:
#   1 (Add Task) -> "Buy Milk"
#   1 (Add Task) -> "Walk Dog"
#   2 (View Tasks)
# Expected Output:
#   1. [ ] Buy Milk
#   2. [ ] Walk Dog
#   Total: 2, Pending: 2

# Test Case 2:
# Input:
#   3 (Mark Done) -> 1
#   2 (View Tasks)
#   4 (Remove Task) -> 2
#   2 (View Tasks)
# Expected Output:
#   (After mark done) 1. [x] Buy Milk
#   (After remove) Only "Buy Milk" remains (as index 1)
#   Total: 1, Pending: 0
