def analyze_journal(journal):
    while True:    
        name = input("Введите имя ученика: ")
        if name in journal:
            subjects = journal[name]
            print(f"Оценки {name}:")
            
            total_marks = 0
            total_grades = 0  
            
            
            for subject, marks in subjects.items():
                total_marks += sum(marks)
                total_grades += len(marks)
                print(f"{subject}: {marks} (средний балл: {sum(marks) / len(marks):.2f})")
            
           
            avg_all = total_marks / total_grades
            print(f"Общий средний балл: {avg_all:.2f}")
            
          
            if avg_all >= 4.5:
                print("Отличник")
            elif avg_all >= 3:
                print("Хорошист")
            else:
                print("Нужно подтянуть учёбу")
        else:
            print("Нет такого студента")
        



journal = {
    "Алиса": {"математика": [5, 4, 5], "русский": [4, 4, 3]},
    "Бек": {"математика": [3, 2, 4], "русский": [5, 5, 5]},
    "Дана": {"математика": [5, 5, 5], "русский": [4, 5, 4]},
}

analyze_journal(journal)









































































