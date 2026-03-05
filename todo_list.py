tasks = []
try:
    with open("tasks.txt","r") as file:
        for line in file:
            tasks.append(line.strip())
except FileNotFoundError:
    print("welcome! no previous tasks found")
while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Delete Task")
    print("4. Exit")  
    choice = input("Select an option: ")
    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        with open("tasks.txt","a") as file:
            file.write(task + "\n")
        print("Done! your task is saved to file")
    elif choice == '2':
        if not tasks:
            print("list is empty")
        else:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
    elif choice == '3':
        try:
            index = int(input("Enter number to delete: "))
            removed_task=tasks.pop(index - 1)
            with open("tasks.txt","w") as file:
                for t in tasks:
                    file.write(t + "\n")          
        except ValueError:
            print("invalid input! please enter a number only.")
        except IndexError:
            print("that task number doesn't exit in the list")
        else:
            print(f"success: '{removed_task}' is deleted")
        finally:
            print("delete attempt completed")
    elif choice == '4':
        print("exit..")
        break
