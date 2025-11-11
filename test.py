# some_string = 'Advers'
# delete = some_string[2:5]
# print(delete)

# ai = 'Aidana'
# ad = 'Adilet'

# print(ai[0], ad[0], ai[1], ad[1], ai[2], ad[2], ai[3], ad[3], ai[4], ad[4], ai[5], ad[5],)

orders = ['Пицца', 'Бургер', 'Суши', 'Салат', 'Паста']

request = int(input('Нажмите на 1 - если хотите добавить новое блюдо \nНажмите на 2 - если хотите проверить есть ли это блюдо\nНажмите 3 - если хотите удалить блюдо\nНажмите 4 - если хотите добавить блюдо\nВаш выбор:'))
if request == 1:
    new_name = input('Введите блюдо для добвления добавления: ').title()
    orders.append(new_name)
    print(orders)
elif request == 2:
    name = input('Введите блюдо для поиска: ').title()
    if name in orders:
        print(name)
    else:
        print('Нет такого имени')
elif request == 3:
    delname = input('Введите блюдо для удаления: ').title()
    if delname in orders:
        orders.remove(delname)
        print('Блюдо', delname, 'удалено')
        print(orders)
    else:
        print('Нет такого имени')
elif request == 4:
    dobname = input('Введите блюдо для добавления: ').title()
    orders.append(dobname)
    print('Ваше блюдо', dobname, 'Добавлено в меню')
