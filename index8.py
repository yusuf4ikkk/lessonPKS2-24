# # Условие: Напиши программу, которая:
while True:
    print("""
    1. Добавляет заказ (блюдо, количество, цена)
    2. Показывает все заказы
    3. Ищет заказы по названию блюда
    4. Подсчитывает общую выручку
    5. Завершает работуу по выбору пользователя
    """)

    choice = input("Выбериет блюдо: ")

    if choice == '1':
        dish = input("Блюдо: ")
        quantity = input("Количество: ")
        price = input("Цена: ")
        with open('orders.txt', 'a', encoding='utf-8') as file:
            file.write(f"{dish},{quantity},{price}\n")

    elif choice == '2':
        with open('orders.txt', 'r', encoding='utf-8') as file:
            print(file.read())

    elif choice == '3':
        keyword = input("Слово для поиска: ")
        with open('orders.txt', 'r', encoding='utf-8') as file:
            for line in file:
                if keyword in line:
                    print("Найдено:", line.strip())

    elif choice == '4':
        total = 0
        with open('orders.txt', 'r', encoding='utf-8') as file:
            for line in file:
                dish, quantity, price = line.strip().split(',')
                total += int(quantity) * float(price)
        print("Общая выручка:", total)

    elif choice == '5':
        break

    else:
        print("Неверный ввод\n")
