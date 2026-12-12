
def show_menu():
    print("\n--- МОЙ СПИСОК ДЕЛ ---")
    print("1. Добавить задачу")
    print("2. Показать задачи")
    print("3. Отметить выполненной")
    print("4. Удалить задачу")
    print("5. Выход")
    print("6. Помощь")

def add_task(tasks):
    title = input("Введите название: ").strip()
    if not title:
        print("Ошибка: название не может быть пустым.")
        return
    tasks.append({"title": title, "done": False})
    print("Задача добавлена!")

def view_tasks(tasks):
    if not tasks:
        print("Список пуст.")
        return
    for i, task in enumerate(tasks, 1):
        status = "[V]" if task["done"] else "[ ]"
        print(f"{i}. {status} {task['title']}")

def mark_done(tasks):
    view_tasks(tasks)
    if not tasks: return
    try:
        num = int(input("Введите номер задачи: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("Статус обновлен!")
        else:
            print("Ошибка: неверный номер.")
    except ValueError:
        print("Ошибка: введите число.")

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks: return
    try:
        num = int(input("Введите номер для удаления: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Задача удалена.")
        else:
            print("Ошибка: неверный номер.")
    except ValueError:
        print("Ошибка: введите число.")

def main():
    tasks = []
    while True:
        show_menu()
        try:
            choice = int(input("Выберите пункт: "))
        except ValueError:
            print("Ошибка: пожалуйста, введите цифру от 1 до 5.")
            continue

        if choice == 1: add_task(tasks)
        elif choice == 2: view_tasks(tasks)
        elif choice == 3: mark_done(tasks)
        elif choice == 4: delete_task(tasks)
        elif choice == 5: 
            print("Выход...")
            break
        elif choice == 6:
            print("\n--- ПОМОЩЬ ---")
            print("1 - добавить задачу")
            print("2 - посмотреть задачи")
            print("3 - отметить выполненной")
            print("4 - удалить задачу")
            print("5 - выйти")
        else:
            print("Ошибка: неверный пункт меню.")

if __name__ == "__main__":
    main()