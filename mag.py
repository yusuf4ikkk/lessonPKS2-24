def fitnes_center(plans, services, clients):
    total = 0
    orders = []
    name = input("Ваше имя: ").title().strip()

    if name in clients:
        print(f"С возвращением, {name}!")
        level = clients[name]['уровень']
        points = clients[name]['баллы']
    else:
        print("Добро пожаловать в фитнес-центр!")
        level = input("Ваш уровень подготовки [начальный / средний / продвинутый]: ").strip().lower()
        clients[name] = {'уровень': level, "баллы": 0, "история": []}
        points = 0
    level_rank = {'начальный': 1, 'средний': 2, 'продвинутый': 3}
    if level not in level_rank:
        print("Ошибка: неверный уровень подготовки.")
        return

    while True:
        print("Доступные абонементы:")
        for plan, info in plans.items():
            print(f"- {plan}: {info['цена']} сом, мест: {info['места']}, уровень: {info['уровень']}, тренировок: {info['тренировок']}")

        choice = input("Выберите абонемент (или 'стоп'): ").title().strip()
        if choice == 'Стоп':
            break

        if choice not in plans:
            print("Такого абонемента нет.")
            continue

        if plans[choice]["места"] == 0:
            print("Мест на этот тариф не осталось.")
            continue
        if level_rank[level] < level_rank[plans[choice]['уровень']]:
            print("Ваш уровень недостаточен для этого абонемента.")
            continue

        try:
            count = int(input("Сколько абонементов хотите купить? "))
        except ValueError:
            print("Ошибка: введите число.")
            continue

        if count <= 0:
            print("Количество должно быть положительным.")
            continue
        if count > plans[choice]["места"]:
            print(f"Недостаточно мест. Доступно: {plans[choice]['места']}")
            continue

        print(f"Дополнительные услуги: {', '.join(services.keys())} (или 'нет')")
        choice_service = input("Введите услуги через запятую: ").title().strip()
        extra_cost = 0
        chosen_services = []

        if choice_service.lower() != "нет":
            for serv in [s.strip().title() for s in choice_service.split(',')]:
                if serv in services:
                    extra_cost += services[serv]
                    chosen_services.append(serv)
                else:
                    print(f"Услуги '{serv}' нет, пропускаю.")

        price = (plans[choice]["цена"] + extra_cost) * count
        total += price
        orders.append({
            "тариф": choice,
            "кол-во": count,
            "услуги": chosen_services,
            "сумма": price
        })

        plans[choice]["места"] -= count
        print(f"Добавлено: {choice} x{count}, сумма {price} сом")

    if not orders:
        print("Вы ничего не выбрали.")
        return

    print(f"Итог без скидки: {total} сом")

    if total > 120000:
        discount = total * 0.15
        total -= discount
        print(f"Применена скидка 15% (-{int(discount)} сом)")

    if points > 0:
        use_points = input(f"У вас {int(points)} бонусных баллов. Использовать? (да/нет): ").lower()
        if use_points == 'да':
            if points >= total:
                print("Баллов достаточно, оплата полностью покрыта!")
                points -= total
                total = 0
            else:
                total -= points
                print(f"Использовано {int(points)} баллов (-{int(points)} сом).")
                points = 0
    bonus = total * 0.05
    clients[name]['баллы'] = points + bonus
    clients[name]['история'].append({
        "покупки": orders,
        "итого": total,
        "начислено_баллов": bonus
    })

    print("\n=== Итог заказа ===")
    for o in orders:
        print(f"{o['тариф']} x{o['кол-во']}, услуги: {', '.join(o['услуги']) if o['услуги'] else 'нет'}, сумма: {o['сумма']} сом")
    print(f"К оплате: {int(total)} сом")
    print(f"Начислено бонусных баллов: {int(bonus)}")
    print(f"Ваш баланс баллов: {int(clients[name]['баллы'])}")

    print("\nСпасибо за покупку!")


plans = {
    "Месячный": {"цена": 10000, "места": 10, "уровень": "начальный", "тренировок": 12},
    "Полугодовой": {"цена": 45000, "места": 5, "уровень": "средний", "тренировок": 72},
    "Годовой": {"цена": 80000, "места": 3, "уровень": "продвинутый", "тренировок": 150}
}
services = {
    "Тренер": 5000,
    "Питание": 3000,
    "Бассейн": 4000
}
clients = {}

fitnes_center(plans, services, clients)
