students = []

def add_child():
    name = input("Введите имя: ")
    age = int(input("Введите возраст: "))
    ball = int(input("Введите баллы: "))
    fav_pred = input("Любимый предмет: ")

    if len(name) < 3 or len(name) > 16:
        print("Введите имя корректно — от 3 до 16 символов.")
        return  

    student = {
        "имя": name,
        "возраст": age,
        "баллы": ball,
        "любимый_предмет": fav_pred
    }

    students.append(student)
    print(f"Ученик {name} добавлен!")

def del_child():
    nams = input("Введите имя ученика для удаления: ")
    for i, student in enumerate(students):
        if student["имя"] == nams:
            with open('students.txt', 'a', encoding='utf-8') as file:
                file.write(f"Студент {student['имя']}, {student['возраст']}лет, {student['баллы']} баллов, предмет:{student['любимый_предмет']}удален\n")
            del students[i]
            print(f"Ученик {nams} удалён!")
            return 
    print("Нет такого студента") 

def pros():
    try:
        with open('students.txt', 'r', encoding='utf-8') as file:
            lines = file.readlines()
            if not lines:
                print("Файл пуст.")
                return

            for line in lines:
                
                parts = line.strip().split(',')
                if len(parts) < 4:
                    print(line.strip())  
                    continue

                
                name = parts[0].replace('Студент ', '').strip()
                age = parts[1].replace('лет', '').strip()
                score = parts[2].replace('баллов', '').strip()
                subject = parts[3].replace('предмет:', '').replace('удален', '').strip()

                print(f"Имя: {name}")
                print(f"Возраст: {age}")
                print(f"Баллы: {score}")
                print(f"Любимый предмет: {subject}")
                print("-" * 30)

    except FileNotFoundError:
        print("Файл с удалёнными студентами не найден.")

def edit_child():
    name = input("Введите имя ученика для изменения: ")
    

    for student in students:
        if student["имя"] == name:
            print(f"Найдён ученик: {student}")
            
            field = input("Что хотите изменить? (имя/возраст/баллы/любимый_предмет): ").lower()
            
            if field not in ["имя", "возраст", "баллы", "любимый_предмет"]:
                print("Нет такого поля для изменения.")
                return
            
            new_value = input(f"Введите новое значение для {field}: ")
            

            if field in ["возраст", "баллы"]:
                if not new_value.isdigit():
                    print(f"Ошибка: {field} должно быть числом.")
                    return
                new_value = int(new_value)
            
            if field == "имя":
                if len(new_value) < 3 or len(new_value) > 16:
                    print("Введите имя корректно — от 3 до 16 символов.")
                    return
            
            student[field] = new_value
            print(f"Данные ученика обновлены: {student}")
        else:  
            print(f"Ученик с именем {name} не найден.")


while True:
    print("Выберите действие:")
    print("1 — Добавить ученика")
    print("2 — Удалить ученика")
    print("3 — Просмотр всех учеников")
    print("4 — Просмотр всех учеников")
    print("0 — Выйти")
    na = input("Ваш выбор: ")

    if na == "1":
        add_child()
    elif na == "2":
        del_child()
    elif na == "3":
        pros()
    elif na == "4":
        edit_child()

    elif na == "0":
        print("Выход из программы.")
        break
    else:
        print("Некорректный выбор. Попробуйте ещё раз.")


