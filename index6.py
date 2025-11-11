# Новая тема:
# lambda - анонимные функции 
# встроенные функции
#     map() - применяет функцию к каждому элементу
#     filter() - оставляет только те элементы, для которых функция возвращает True
#     sorted() - сортирует список по заданному ключу
#     max() min() - возвращает максимальный/минимальный элемент
#     sum() - возвращает сумму элементов
#     any() - возвращает True, если хотя бы один элемент истинный
#     zip() - объединяет несколько итерируемых объектов в кортежи
#     enumerate() - нумерует элементы итерируемого объекта
def numpl(x,y):
    return x * y
print(numpl(4,7))

np = lambda x,y: x + y
print(np(5,6))
################################################################
orders = ['чай', 'Кофе', 'молоко', 'Капучино', 'латте']
# 1) отфильтровать заказы длинее 4 символов
long_orders = list(filter(lambda order: len(order) > 4, orders))
print(long_orders)
# 2) показать заказы начинающиеся на букву "к", без учета регистра
k_orders = list(filter(lambda k: k.lower().startswith('к'), orders))
print(k_orders)
# 3)Преобразовать все  что внутри в верхний регистр
up_orders = list(map(lambda up: up.upper(), orders))
print(up_orders)

orders  = [
    {"название": "Кофе", "цена": 120, "категория": "напиток"},
    {"название": "Чай", "цена": 80, "категория": "напиток"},
    {"название": "Пирог", "цена": 150, "категория": "десерт"},
    {"название": "Салат", "цена": 200, "категория": "основное"},

]

dishes = list(filter(lambda dish: dish["цена"] > 150, orders))
print(dishes)

most_expensive = max(orders, key=lambda most: most["цена"])
print(most_expensive)


sort_dishes = sorted(orders, key=lambda dish: dish["цена"])
print(sort_dishes)
for dish in sort_dishes:
    print(f"{dish['название']} - {dish['цена']}")

desert = any(map(lambda des: des["категория"] == "десерт", orders))
print(desert)
























































