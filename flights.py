def airline_booking(flights):
    cart = {}  
    total_cost = 0  
    while True:
        city = input("Введите город направления (или 'выход' для завершения): ").strip().title()
        
        if city == 'Выход':
            break
        
        if city not in flights:
            print("Такого направления нет.")
            continue
        
        flight = flights[city]
        available_seats = flight["места"]
        price = flight["цена"]
        
        if available_seats == 0:
            print("Билеты закончились.")
            continue
        
        
        try:
            tickets = int(input(f"Сколько билетов хотите купить? "))
        except ValueError:
            print("Введите корректное количество билетов.")
            continue
        
        if tickets > available_seats:
            print("Недостаточно мест.")
        else:
            
            flights[city]["места"] -= tickets
            total_cost += tickets * price
            
           
            if city in cart:
                cart[city] += tickets
            else:
                cart[city] = tickets
            
            print(f"Вы купили {tickets} билетов в {city}.")
    
    
    if total_cost > 20000:
        discount = total_cost * 0.2
        total_cost -= discount
        print(f"Скидка 20%: {discount:.2f} сом.")
    
    
    print("\nКупленные билеты:")
    for city, tickets in cart.items():
        print(f"{city}: {tickets} билетов")
    
    print(f"\nОбщая стоимость: {total_cost:.2f}сом.")
    
    print("\nОстаток мест по направлениям:")
    for city, data in flights.items():
        print(f"{city}: {data['места']} мест")


flights = {
    "Москва": {"цена": 8000, "места": 5},
    "Стамбул": {"цена": 12000, "места": 3},
    "Париж": {"цена": 15000, "места": 2},
    "Бишкек": {"цена": 5000, "места": 6},
}

airline_booking(flights)


