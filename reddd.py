# def car_rental(cars, services):
#     orders = []

#     name = input("Введите ваше имя: ")
#     passengers = int(input("Сколько пассажиров будет с вами?: "))

#     while True:
#         for name in cars:
#             print(name, end=", ")
#         choice = input("Введите категорию машины для аренды (или 'стоп' для завершения): ").title()
#         if choice.lower() == "стоп":
#             break

#         if choice not in cars:
#             print("Такой категории нет!")
#             continue

#         if cars[choice]["машины"] <= 0:
#             print("К сожалению, в этой категории машины закончились.")
#             continue

#         if passengers > cars[choice]["макс_пассажиров"]:
#             print(f"В {choice} помещается максимум {cars[choice]['макс_пассажиров']} пассажиров.")
#             continue

        
#         try:
#             days = int(input("На сколько дней хотите арендовать?: "))
#         except ValueError:
#             print("Введите число!")
#             continue

#         print("Дополнительные услуги:", ", ".join(services.keys()))
#         selected_services = input("Введите услуги через запятую (или оставьте пустым): ").split(",")
        

        
#         base_price = cars[choice]["цена"] * days
#         services_price = sum(services[s] * days for s in selected_services)
#         total = base_price + services_price

        
#         orders.append({
#             "категория": choice,
#             "дни": days,
#             "услуги": selected_services,
#             "сумма": total
#         })

        
#         cars[choice]["машины"] -= 1

#         print(f"Машина {choice} забронирована на {days} дней. Стоимость: {total} сом.\n")


#     if not orders:
#         print("Заказов нет.")
#         return
#     for order in orders:
#         total_sum = sum(order["сумма"])


#     discount = 0
#     if total_sum > 20000:
#         discount = total_sum * 0.1
#         total_sum -= discount

#     print("Итоговый заказ:")
#     for order in orders:
#         print(f"- {order['категория']} на {order['дни']} дней, услуги: {', '.join(order['услуги']) if order['услуги'] else 'без услуг'} → {order['сумма']} сом")

#     if discount > 0:
#         print(f"Скидка 10%: -{int(discount)} сом")

#     print(f"Итоговая сумма к оплате: {int(total_sum)} сом")

#     print("Остаток машин по категориям:")
#     for cat, info in cars.items():
#         print(f"{cat}: {info['машины']} шт.")



# cars = {
#     "Эконом": {"цена": 2000, "машины": 5, "макс_пассажиров": 4},
#     "Комфорт": {"цена": 3500, "машины": 3, "макс_пассажиров": 5},
#     "Бизнес": {"цена": 6000, "машины": 2, "макс_пассажиров": 5},
#     "Внедорожник": {"цена": 8000, "машины": 2, "макс_пассажиров": 7}
# }
# services = {
#     "Детское кресло": 500,
#     "GPS-навигация": 700,
#     "Страховка": 1500
# }

# car_rental(cars, services)


a = int(input())
if a == 0:
    print("Это ноль")
elif a > 0:
    print("Это положительное число")
else:
    print("Это отрицательное число")