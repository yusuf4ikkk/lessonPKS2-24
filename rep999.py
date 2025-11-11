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
    name = input("Введите имя студента: ").title().strip()

    student = students.get(name)
    if not student:
        print("Студент не найден")
        return

    print(f"\nИнформация о студенте {name}:")
    print(f"Группа: {student['группа']}")
    print(f"Возраст: {student['возраст']}")

    оценки = student.get("оценки", {})
    if not оценки:
        print("Оценки: нет данных")
    else:
        print("Оценки:")
        for предмет, баллы in оценки.items():
            if баллы:
                средний = sum(баллы) / len(баллы)
            else:
                средний = 0
            баллы_строкой = ', '.join(map(str, баллы))
            print(f"  {предмет}: {баллы_строкой} (средний балл: {средний})")
def calculate_average(student):
    all_marks = []
    for marks in student["оценки"].values():
        all_marks.extend(marks)
    return sum(all_marks) / len(all_marks) if all_marks else 0


def show_top_students(students):
    if not students:
        print("Нет студентов")
        return

    averages = [(name, calculate_average(data)) for name, data in students.items()]
    averages.sort(key=lambda x: x[1], reverse=True)

    print("Топ студентов по среднему баллу:")
    for name, avg in averages[:5]:
        print(f"{name}: {avg:.2f}")


def expel_students(students):
    expelled = []
    for name in list(students.keys()):
        if calculate_average(students[name]) < 50:
            expelled.append(name)
            del students[name]
            print(f"Студент {name} отчислен за низкую успеваемость")

# Главная программа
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

        





                       
                          
                            
                               

                                   
                                       
                                          
                                                 
                                                     
                                                        
                                                         
                                                           
                                                            
                                                               
                                                                   
                                                                          
                                                                           


