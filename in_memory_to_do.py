to_do_list = []


def add_task():
    task = input("enter task: ")
    to_do_list.append(task)


def remove_task():
    task = input("enter task to remove: ")
    if task in to_do_list:
        to_do_list.remove(task)
        print("task removed")
    else:
        print("task not found")


def view_task():
    for index, task in enumerate(to_do_list):
        print(f"{index+1}.{task}")


def mark_task():
    for index, task in enumerate(to_do_list):
        print(f"{index+1}.{task}")
    choice = get_number("enter task to mark")
    if choice == index+1:
        print("marked")


def get_number(prompt):
    while True:
        try:
            number = int(input(prompt))
            break
        except:
            print("enter a valid number")

    return number


def main():
    while True:
        print("="*30)
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Task")
        print("4. Mark Task")
        print("5. Exit")
        print("="*30)

        choice = get_number("enter your choice (1/2/3/4/5): ")

        if choice == 1:
            add_task()
        elif choice == 2:
            remove_task()
        elif choice == 3:
            view_task()
        elif choice == 4:
            mark_task()
        elif choice == 5:
            break
        else:
            print("Invalid Number")


if __name__ == "__main__":
    main()
