def toy_store(toys):
    basket = {}           
    total = 0      
    while True:
        name = input("Введите название игрушки (или 'стоп' для завершения): ").strip().lower()

        if name == "стоп":
            break
        if name not in toys:
            print("Такой игрушки нет")  
            continue

        if toys[name]["количество"] == 0:
            print("Этой игрушки нет в наличии")
     
        try:
            kol = int(input(f"Сколько '{name}' хотите купить? "))
        except ValueError:
            print("Введите целое число!")
            continue

        if kol <= 0:
            print("Количество должно быть положительным")
            continue
        elif kol > toys[name]["количество"]:
            print("Недостаточно на складе")
            continue
        toys[name]["количество"] -= kol
        cost = kol * toys[name]["цена"]
        total += cost


        if name not in basket:
            basket[name] = {"цена": toys[name]["цена"], "количество": kol}
        else:
            basket[name]["количество"] += kol

        print(f"Добавлено: {kol} x '{name}' на сумму {cost} сом")

 
    print("\n--- Итоговая покупка ---")
    if basket:
        for item, info in basket.items():
            print(f"{item} - {info['количество']} по {info['цена']} сом")
        print(f"Общая стоимость: {total} сом")
    else:
        print("Вы ничего не купили.")



toys = {
    "мяч": {"цена": 100, "количество": 5},
    "кукла": {"цена": 300, "количество": 2},
    "машинка": {"цена": 250, "количество": 3},
    "пазл": {"цена": 150, "количество": 4},
    "медвежонок": {"цена": 500, "количество": 1}
}


toy_store(toys)














































































