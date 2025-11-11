usl = """
1. Показать всех учеников
2. Добавить ученика """







students = {
    'Нурислам': {
        'Математика':[5, 4],
        'История': [3,4]
    },
    'Арген': {
        'Физика': [4,5],
        'Литература':[5]
    }
}
print(usl)
while True:
    req = input('Выберите действие')
    if req == '1':
        for name, predmets in students.items():
            print(name)
            for pred, bal in predmets.items():
                print(f"  {pred}: {bal}")
    elif req == '2':
        name = input("Добавить ученика")
        students[name] = {}
    elif req == '3':
        name = input("К какому ученику добавить предмет:")
        predmet = input('Добавить предмет ученику')
        students[name][predmet]












































































