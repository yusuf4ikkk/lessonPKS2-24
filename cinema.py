# def cinema_booking(cinema):
#     cart = {}
#     total = 0

#     while True:
#         film = input("Введите название фильма (или 'стоп' для завершения): ").title()

#         if film == "стоп":
#             break

#         if film not in cinema:
#             print("Нет такого фильма")
#             continue

#         if cinema[film]["места"] == 0:
#             print("Билеты на этот фильм закончились")
#             continue

#         try:
#             qty = int(input("Сколько билетов хотите купить? "))
#         except ValueError:
#             print("Введите число")
#             continue

#         if qty <= 0:
#             print("Количество должно быть больше нуля.")
#             continue

#         if qty > cinema[film]["места"]:
#             print("Недостаточно билетов.")
#             continue

#         cinema[film]["места"] -= qty
#         cart[film] = cart.get(film, 0) + qty
#         total += qty * cinema[film]["цена"]
#         print(f"Куплено {qty} билетов на «{film}». Осталось мест: {cinema[film]['места']}")

#     if total > 1000:
#         total *= 0.9
#         print("Скидка 10% ")

#     print("Ваш заказ:")
#     if cart:
#         for f, q in cart.items():
#             print(f"  {f}: {q} билет(ов)")
#     else:
#         print("корзина пуста")
#     print(f"Итоговая сумма: {total:.2f} сом")

# cinema = {
#     "Аватар": {"цена": 400, "места": 5},
#     "Дюна": {"цена": 350, "места": 3},
#     "Шрек": {"цена": 200, "места": 10},
#     "Чебурашка": {"цена": 250, "места": 4}
# }

# cinema_booking(cinema)






a = "ab"
b = "aa"

if a == b:
    print(a)
    print(f"{b}(2)")

else:
    print(a)
    print(b)




































