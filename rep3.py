store = {
    'Хлебобулочные': {"Хлеб": 30, "Булочка": 20},
    "Мясо": {"Курица": 150, "Говядина": 700},
    "Напитки": {"Сок": 100, "Вода": 30}
}
while True:
    req = int(input("1. Показать товары\n2. Добавить товар\n3. Удалить товар\n4. Показать чек и товары\n5. Показать самый дорогой и дешевый товар\n6. Показать количество товаров в магазине\nВыберите действие: "))
    cart = []
    if req == 1:
        for category, prod in store.items():
            print(f"\nКатегория: {category}")
            for prods, sam in prod.items():
                print(f"Продукты: {prods}")
                print(f"Стоимость: {sam}")  

    elif req == 2:
        for category in store:
            print(category)
        category = input("Введите категорию: ").title()
        if category in store:
            print('Тоовары в категории', category)
            for product, price in store[category].items():
                print(f"   -  '{product}' = {price} сом")
                product = input('Введите название товара: ').title()
                if product in store[category]:
                    cart.append(store[category][[product]])
                    print(cart)
                    print(f"{product} добавлен в корзину")
                else:
                    print('Нет такого товара')
        else:
            print("Такой категории нет")

















