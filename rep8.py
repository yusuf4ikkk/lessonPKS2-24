usl = """
1. Показать список фильмов.
2. Купить билет на фильм (с ценами и возрастными ограничениями).
3. Отменить билет по имени зрителя.
4. Показать все купленные билеты.
5. Посчитать общую выручку кинотеатра.
6. Выйти из программы.
"""

movies = {
    "Интерстеллар": (300, 12),
    "Начало": (250, 16),
    "Матрица": (200, 16),
    "Аватар": (350, 12),
}

# Словарь купленных билетов: имя зрителя -> (название фильма, цена)
tickets = {}

while True:
    print(usl)
    req = int(input("Выберите действие: "))
    
    if req == 1:
        for name, (price, age) in movies.items():
            print(f"{name}: {price} сом (Возраст: {age}+)")
    
    elif req == 2:
        viewer = input("Введите ваше имя: ")
        film = input("Введите название фильма: ")
        age = int(input("Введите ваш возраст: "))
        
        if film in movies:
            price, min_age = movies[film]
            if age >= min_age:
                tickets[viewer] = (film, price)
                print(f"Билет на '{film}' успешно куплен за {price} сом.")
            else:
                print(f"Извините, возрастное ограничение для этого фильма: {min_age}+.")
        else:
            print("Такого фильма нет в списке.")
    
    elif req == 3:
        viewer = input("Введите имя для отмены билета: ")
        if viewer in tickets:
            del tickets[viewer]
            print("Билет успешно отменен.")
        else:
            print("На это имя не был куплен билет.")
    
    elif req == 4:
        if tickets:
            for viewer, (film, price) in tickets.items():
                print(f"{viewer} — {film} ({price} сом)")
        else:
            print("Нет купленных билетов.")
    
    elif req == 5:
        revenue = sum(price for _, price in tickets.values())
        print(f"Общая выручка: {revenue} сом")
    
    elif req == 6:
        print("Выход из программы.")
        break
    
    else:
        print("Неверный ввод. Попробуйте снова.")



















































































































































