from services.task_service import add_task, view_task, complete_task, delete_tasks

def main():
    while True:
        print("\n===TASK MANAGER===")
        print("1. add task")
        print("2. view task")
        print("3. complete task")
        print("4. delete task")
        print("5. exit")

        choice = input("enter your choice:")
        if choice == "1":
            title = input("enter your title:")
            add_task(title)
        elif choice == "2":
            view_task()
        elif choice == "3":
            num = int(input("enter your number:"))
            complete_task(num)
        elif choice == "4":
            n=int(input("enter the number:"))
            delete_tasks(n)
        elif choice == "5":
            print("exiting")
            break
        else:
            print("invalid choice")
if __name__ == "__main__":
    main()