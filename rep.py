menu_food = {
    'Плов':250,
    'Манты':300,
    'Лагман':280,
    'Шашлык':400,
    'Бешбармак':500,
}

menu_drinks = {
    'Чай':50,
    'Кофе':120,
    'Кумыс':150,
    'Айран':80,
    'Сок':100,
}

cart = []
while True:
    req = int(input('1.Показать мнею блюд\n2. Показать меню напитков\n3. Заказать блюдо\n4. Заказать напиток\n5. Показать корзину и итоговую сумму\n6. Выйти\nЧто желаете?: '))
    if req == 1:
        for k, v in menu_food.items():
            print(f"{k}: {v}сом")
    elif req == 2:
        for m, n in menu_drinks.items():
            print(f"{m}: {n}сом")
    elif req == 3:
        print(menu_food.items())
        name_food = input('Выберите блюдо:')
        if name_food in menu_food:
            cart.append(menu_food[name_food])
            print(cart)
    elif req == 4:
        print(menu_drinks.items())
        name_drink = input('Выберите блюдо:')
        if name_drink in menu_drinks:
            cart.append(menu_drinks[name_drink])
            print(cart)




     











































































