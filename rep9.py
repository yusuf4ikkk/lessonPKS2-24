def order(menu):
    total = 0
    while True:
        for dish, price in menu.items():
            print(f"{dish} — {price} сом")
        dish = input("Введите название блюда (или 'стоп' для завершения): ").strip().lower()
        if dish == 'стоп':
            break
        if dish not in menu:
            print("Нет такого блюда")
            continue
        try:
            kol = int(input("Сколько заказать? "))
            if kol < 1:
                print("Количество должно быть положительным числом")
                continue
        except ValueError:
            print("Введите корректное число")
            continue
        
        total += menu[dish] * kol
        print(f"Добавлено {kol} x {dish} на сумму {menu[dish] * kol} сом")
    
    print(f"Общая сумма заказа: {total} сом")
    return total


menu = {
    "бургер": 150,
    "пицца": 500,
    "салат": 200,
    "суп": 120
}

order(menu)