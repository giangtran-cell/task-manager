from tasks import add_task, list_tasks, complete_task, delete_task


def show_menu():
    print("=== Task Manager ===")
    print("1. List tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Quit")
    print("====================")


def main():
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            list_tasks()
        elif choice == "2":
            title = input("Task name: ").strip()
            if title:
                add_task(title)
        elif choice == "3":
            list_tasks()
            task_id = input("Task ID to complete: ").strip()
            if task_id.isdigit():
                complete_task(int(task_id))
        elif choice == "4":
            list_tasks()
            task_id = input("Task ID to delete: ").strip()
            if task_id.isdigit():
                delete_task(int(task_id))
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()
