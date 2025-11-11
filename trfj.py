def add_students(students):
    name = input("Введите имя: ").title().strip()
    group = input("Введите название группы: ").strip()
    try:
        age = int(input("Введите возраст: "))
    except ValueError:
        print("Вводите только цифры")
        return
    if name in students:
        print("Такой студент уже существует")
        return
    students[name] = {"группа": group, "возраст": age, "оценки": {}}
    print(f"Студент {name} успешно добавлен")


def add_subject(subjects):
    name = input("Введите название предмета: ").strip()
    if name in subjects:
        print("Такой предмет уже есть")
        return
    teacher = input("Введите Имя и Фамилию учителя: ").strip()
    subjects[name] = teacher
    print(f"Предмет '{name}' и преподаватель '{teacher}' успешно добавлены.")


def add_mark(students, subjects):
    name = input("Введите имя студента: ").title().strip()
    if name not in students:
        print("Такого студента нет")
        return

    subject = input("Введите название предмета: ").strip()
    if subject not in subjects:
        print("Такого предмета нет")
        return

    try:
        mark = int(input("Введите оценку (0-100): "))
        if not 0 <= mark <= 100:
            raise ValueError
    except ValueError:
        print("Оценка должна быть числом от 0 до 100")
        return

    if subject not in students[name]["оценки"]:
        students[name]["оценки"][subject] = []
    students[name]["оценки"][subject].append(mark)

    print(f"Оценка {mark} добавлена студенту {name} по предмету {subject}")


def show_student_info(students):
    group = input("Введите название группы: ").strip()
    group_students = {}
    for name, data in students.items():
        if data["группа"].lower() == group:
            avg = calculate_average(data)
            group_students[name] = avg
    if len(group_students) == 0:
        print("Нет студентов в этой группе")
        return
    sorted_names = sorted(group_students.keys())
    print(f"Топ студентов группы {group}")
    for name in sorted_names:
        print(f"{name} - средний балл {group_students[name]}")
def calculate_average(student):
    total_marks = 0
    count = 0
    for marks in student["оценки"].values():
        total_marks += sum(marks)
        count += len(marks)
    return total_marks / count if count > 0 else 0
def show_top_students(students):
    top_students = {}
    for name, data in students.items():
        avg = calculate_average(data)
        top_students[name] = avg
    if len(top_students) == 0:
        print("Нет студентов для отображения")
        return
    sorted_students = sorted(top_students.items(), key=lambda x: x[1], reverse=True)[:3]
    print("Топ 3 студента по среднему баллу:")
    for name, avg in sorted_students:
        print(f"{name} - средний балл {avg}")


def expel_students(students):
    expelled = []
    for name, data in list(students.items()):
        avg = calculate_average(data)
        if avg < 50:
            expelled.append(name)
            del students[name]
    if expelled:
        print("Отчислены студенты:")
        for name in expelled:
            print(name, end=", ")
    else:
        print("Нет студентов для отчисления")

students = {}   
subjects = {}   
    
while True: 
    print("""   
1. Регистрировать студентов.    
2. Добавлять предметы.  
3. Назначать оценки по предметам.   
4. Показать информацию о студенте.  
5. Показывать топ студентов.    
6. Проверять, кто подлежит отчислению (если средний балл < 50). 
0. Выход из системы.    
""")    
    
    try:    
        choice = int(input("Выберите действие: "))  
    except ValueError:  
        print("Введите номер действия") 
        continue    
        
    if choice == 1: 
        add_students(students)  
    elif choice == 2:   
        add_subject(subjects)   
    elif choice == 3:   
        add_mark(students, subjects)    
    elif choice == 4:   
        show_student_info(students) 
    elif choice == 5:   
        show_top_students(students) 
    elif choice == 6:   
        expel_students(students)    
    elif choice == 0:   
        print("Выход из системы.")  
        break   
    else:   
        print("Неверный выбор. Попробуйте снова.")  