def hotel_booking(hotel):
    bookings = []
    total_sum = 0
    
    name = input("Введите ваше имя: ").strip()

    while True:
        guests_input = input("Введите количество гостей (или 'стоп' для завершения): ").strip()
        if guests_input.lower() == "стоп":
            break
        if not guests_input.isdigit() or int(guests_input) <= 0:
            print("Введите корректное положительное число гостей.")
            continue
        guests = int(guests_input)
        
        category = input("Введите категорию номера для бронирования: ").strip().title()
        if category.lower() == "стоп":
            break
        
        if category not in hotel:
            print("Такого номера нет")
            continue
        
        room = hotel[category]
        
        if room["места"] <= 0:
            print("Номеров больше нет")
            continue
        
        if guests > room["макс_гостей"]:
            print("Слишком много гостей для этого номера")
            continue
        
        nights_input = input("Введите количество ночей: ").strip()
        if not nights_input.isdigit() or int(nights_input) <= 0:
            print("Введите корректное положительное число ночей.")
            continue
        nights = int(nights_input)
        
        price = room["цена"] * nights
        bookings.append({"номер": category, "ночи": nights, "цена": price})
        total_sum += price
        room["места"] -= 1  
        
        print(f"Бронирование оформлено: {category}, {nights} ночей, цена {price} сом.")
    
    if total_sum > 20000:
        discount = total_sum * 0.15
        total_sum -= discount
        print(f"Вам предоставлена скидка 15%: -{discount} сом.")
    
    print("Список бронирований:")
    for b in bookings:
        print(f"Номер: {b['номер']}, Ночи: {b['ночи']}, Цена: {b['цена']} сом")
    
    print(f"Общая сумма к оплате: {total_sum} сом")
    print("Остаток номеров по категориям:")
    for cat, info in hotel.items():
        print(f"{cat}: {info['места']} мест осталось")

hotel = {
    "Стандарт": {"цена": 3000, "места": 5, "макс_гостей": 2},
    "Комфорт": {"цена": 5000, "места": 3, "макс_гостей": 3},
    "Люкс": {"цена": 10000, "места": 2, "макс_гостей": 4}
}

hotel_booking(hotel)