def car_rental(cars, services, clients):
    total = 0
    orders = []
    name = input("Ваше имя: ").title().strip()
    try:
        passengers = int(input("Сколько будет пассажиров: "))
    except ValueError:
        print("Ошибка: нужно ввести число.")
        return

    if name in clients:
        print(f"С возвращением, {name}!")
    else:
        print(f"Добро пожаловать, {name}!")
        clients[name] = {"история": []}

    while True:
        print("Доступные категории машин:")
        for car, info in cars.items():
            print(f"{car}: {info['цена']} сом в день, машин: {info['машины']}, максимум пассажиров: {info['макс_пассажиров']}")

        choice = input("Выберите категорию машины (или 'стоп'): ").title().strip()
        if choice == "Стоп":
            break

        if choice not in cars:
            print("Такой категории нет.")
            continue

        if cars[choice]["машины"] == 0:
            print("Машин в этой категории не осталось.")
            continue

        if passengers > cars[choice]["макс_пассажиров"]:
            print(f"Эта машина вмещает максимум {cars[choice]['макс_пассажиров']} пассажиров.")
            continue

        try:
            days = int(input("На сколько дней хотите арендовать: "))
        except ValueError:
            print("Ошибка: введите число.")
            continue

        if days <= 0:
            print("Количество дней должно быть положительным.")
            continue

        print(f"Доп.услуги: {', '.join(services.keys())} (или 'нет')")
        choice_service = input("Введите услуги через запятую: ").title().strip()
        extra_cost = 0
        chosen_services = []

        if choice_service.lower() != "нет":
            for serv in [s.strip().title() for s in choice_service.split(',')]:
                if serv in services:
                    extra_cost += services[serv]
                    chosen_services.append(serv)
                else:
                    print(f"Услуги {serv} нет, пропускаю.")

        price = (cars[choice]["цена"] + extra_cost) * days
        total += price
        orders.append({
            "категория": choice,
            "дни": days,
            "услуги": chosen_services,
            "сумма": price
        })

        cars[choice]["машины"] -= 1
        print(f"Добавлено: {choice} на {days} дн., сумма {price} сом")

    if not orders:
        print("Вы ничего не арендовали.")
        return

    print(f"Итог без скидки: {total} сом")

    if total > 25000:
        discount = total * 0.10
        total -= discount
        print(f"Применена скидка 10% (-{int(discount)} сом)")

    clients[name]["история"].append({
        "аренда": orders,
        "итого": total
    })

    print("=== Итог заказа ===")
    for o in orders:
        print(f"{o['категория']} на {o['дни']} дн., услуги: {', '.join(o['услуги']) if o['услуги'] else 'нет'}, сумма: {o['сумма']} сом")
    print(f"К оплате: {int(total)} сом")

    print("Остаток машин по категориям:")
    for car, info in cars.items():
        print(f"{car}: {info['машины']} шт.")

    print(f"Спасибо за аренду, {name}!")

cars = {
    "Эконом": {"цена": 2000, "машины": 5, "макс_пассажиров": 4},
    "Комфорт": {"цена": 3500, "машины": 3, "макс_пассажиров": 5},
    "Бизнес": {"цена": 6000, "машины": 2, "макс_пассажиров": 5},
    "Внедорожник": {"цена": 8000, "машины": 2, "макс_пассажиров": 7}
}
services = {
    "Детское кресло": 500,
    "Gps-Навигация": 700,
    "Страховка": 1500
}
clients = {}

car_rental(cars, services, clients)
