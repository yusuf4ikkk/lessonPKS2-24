orders = ['Люси', 'Аватар', 'Титаник', 'Матрица', 'Гладиатор']

request = int(input('Нажмите на 1 - если хотите добавить новый фильм \nНажмите на 2 - если хотите проверить есть ли этот фильм\nНажмите 3 - если хотите удалить фильм\nНажмите 4 - если хотите изменить фильм\nВаш выбор:'))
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