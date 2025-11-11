def fitnes_center(plans, services):
    total = 0
    orders = []
    name = input("Ваше имя: ")
    if name in clients:
        print(f"С возвращением, {name}")
        level = clients[name]['уровень']
        points = clients[name]['баллы']
    else:
        print("Добро пожаловать в фитнес зал")    
        level = input("Ваш уровень для тренировок [начальный / средний / продвинутый]: ")
        clients[name] = {'уровень': level, 'баллы': 0, 'история': []}
        points = 0
    level_rank = {'начальный':1, 'средний':2, 'продвинутый':3}
    if level not in level_rank:
        print("Ошибка: неверный уровень")
        return
    

    while True:
        print("Доступные обонементы: ")
        for plan, info in plans.items():
            print(plan, info)
        choice = input("Выберите абонемент (или 'стоп' для завершения) ").title().strip()
        if choice == 0:
            break
        if choice not in plans:
            print("Такого абонемента нет")
            continue
        if plans[choice]["места"] == 0:
            print("Мест не остальнось")
            continue
        if level_rank[level] < level_rank[plans[choice]['уровень']]:
            print("Ваш уровень недостаточен для этого абонемента")
            continue
        try:
            count = int(input("Какое количество абонементов вам нужно "))
        except ValueError:
            print(" Пишите только числа")
            continue
        if count <= 0:
            print("Числа должны быть выше нуля")
            continue
        if count > plans[choice]["места"]:
            print("Недостаточно мест, у нас на этот тариф", plans[choice]["места"])
            continue

        # доп услуги
        choice_service = input(
            f"Доп услуги: {', '.join(services.keys())} или нет"
        )


plans = {
    "Месячный": {"цена": 10000, "места": 10, "уровень": "начальный", "тренировок": 12},
    "Полугодовой": {"цена": 45000, "места": 5, "уровень": "средний", "тренировок": 72},
    "Годовой": {"цена": 80000, "места": 3, "уровень": "продвинутый", "тренировок": 150},
}

services = {
    "Тренер": 5000,
    "Питание": 3000,
    "Бассейн": 4000
}

clients = {}
fitnes_center(plans, services)