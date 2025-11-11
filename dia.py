def amusement_park(park):
    cart = []
    total = 0

    while True:
        age = int(input("Введите ваш возраст: "))
        ticket = input("Введите название аттракциона для покупки билета (или 'выход' для завершения): ").strip().capitalize()

        if ticket == 'Выход':
            break

        if ticket not in park:
            print("Такого аттракциона нет")
            continue

        if park[ticket]["места"] == 0:
            print("Мест больше нет")
            continue

        if age < park[ticket]["возраст"]:
            print("Вам пока нельзя на этот аттракцион")
            continue

        qty = int(input("Какое количество билетов хотите купить? "))

        if qty > park[ticket]["места"]:
            print("Недостаточно мест")
            continue


        cost = qty * park[ticket]["цена"]
        total += cost
        park[ticket]["места"] -= qty
        cart.append((ticket, qty, cost))
        print(f"Вы купили {qty} билет(ов) на '{ticket}' за {cost} сом.")


    discount = 0
    if total > 1500:
        discount = total * 0.10
        total_with_discount = total - discount
    else:
        total_with_discount = total

 
    print("\nВаши покупки:")
    for item in cart:
        print(f"{item[1]} билет(ов) на {item[0]} - {item[2]} сом")

    print(f"Общая сумма без скидки: {total} сом")
    if discount > 0:
        print(f"Скидка: {discount:.2f} сом")
        print(f"Общая сумма со скидкой: {total_with_discount:.2f} сом")
    else:
        print("Скидка не применяется")

    print("Остаток мест по аттракционам:")
    for attraction, info in park.items():
        print(f"{attraction}: {info['места']} мест")


park = {
    "Американские горки": {"цена": 500, "места": 5, "возраст": 12},
    "Колесо обозрения": {"цена": 300, "места": 8, "возраст": 0},
    "Комната страха": {"цена": 400, "места": 4, "возраст": 14},
    "Карусель": {"цена": 200, "места": 6, "возраст": 0},
}

amusement_park(park)