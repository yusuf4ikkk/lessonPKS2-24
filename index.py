# # name = input()

# # print("Hello!", name)
# # print(2025)
# # ==	Проверяет, равны ли значение операндов. Если равны, то условие является истиной	a == b	False
# # !=	Проверяет, равны ли значение операндов. Если НЕ равны, то условие является истиной	a != b	True
# # >	    Проверяет значение левого операнда. Если оно больше, чем значение правого, то условие является истиной	a > b	True
# # <	    Проверяет значение левого операнда. Если оно меньше, чем значение правого, то условие является истиной	a < b	False
# # >=	Проверяет значение левого операнда. Если оно больше, либо равно значению правого, то условие является истиной	a >= b	True
# # <=	Проверяет значение левого операнда. Если оно меньше, либо равно значению правого, то условие является истиной	a <= b	False


# # Типы данных в Python :
#     # int - целые числа (1, 2, 3, -5, -10)
#     # float - числа с плавающей точкой (1.5, 2.75, -3.14)
#     # str - строки (текст) ('Hello', "World")
#     # Boolean = True=1 и False=0 - булевы значения(логические)
# tuple - неизменяемый тип данный
# set - множество, тип данных так же как tuple пишется через круглые скобки, только с исключением на то что они неупорядоченные и могут хранить только уникальные значения
# # Переменные это именованные ячейки памяти, которые хранят в себе даные определенного типа.

# # type() - функция, которая возвращает тип данных
# print(type(45-3.5))
# print(type(45-35))
# print(type(True))
# print(type('Hello'))
# print(int(5.5))
# print(float(6))
# print(int('5'))
# #переменные 
# name1="datkaiym"
# hame2= "aliya"

# # ASCII table
# print("A" > "!")
# print("A" > "a")
# print("#" > "&")

# # множественное присвоение
# num1, num2, num3, = 5, 10, 15
# # свайп переменных
# num1, num2 = num2, num1
# print (num1)
# print (num2)
# print (num3)


# setA = ['jiraf', 'Aibek', 'begemot', 'Gena', 'Gena', 'Mars', '34']
# setA = set(setA)
# print(type(setA))
# setA.add('Nina')
# setA.remove('Aibek')
# setA.pop(4)
# setA.reverse()
# print(setA)

# # dict - dictionary - словари {key:value}
# dict - изменяемый тип данных





names_age = {
    'elnura':184444444,
    'marsel':174444444,
    'marlen':174444444,
    'zahid':194444444,
    'aibike':164444444,
}

num_request = input('1 - Добавить новый номер:\n2 - Удалить номер\n3 - Поиск имени и вывод имени и телефона\n4 - Изменить имя и номер телефона:\nВыберите действие:')
if num_request  == '1':
    new_name = input('Введите имя:').title()
    if len(new_name) > 2 and len(new_name) < 20:
        new_number = input('Введите номер телефона:')
        if len(new_number) == 9:
            names_age[new_name] = new_number
            print(names_age)
        else:
            print('Номер должен состоять из 9 чисел')
    else:
        print('Имя должно быть не менее 3 букв')
elif num_request == '2':
    for i, v in names_age.items():
        print('Имя:', i, 'Номер:', v)
    del_name = input('Введите имя для удаления: ')
    if del_name in names_age.keys():
        del names_age[del_name]
        print(names_age)
    else:
        print(del_name, 'не найден')

elif num_request == '3':
    search_name = input('Введите имя для поиска: ')
    if search_name in names_age.keys():
        print(search_name, names_age[search_name])

    else:
        print('Нет такого имени')     

elif num_request == 4:
    choise = input('1 - Изменить имя\nИзменить номер\nВаше действие: ')
    if choise == '1':
        print(names_age)
        old_name = input('Введите прошлое имя: ')
        if old_name in names_age.keys():
            new_name = input('Введите новое имя: ')
            names_age[new_name]=names_age.pop(old_name)
            print('Контакт успешно изменен')
            print(names_age)
    elif choise == '2':
        name = input('Введите имя которое нужно изменить: ').title()
        if name in names_age:
            new_phone = input('Введите номер: ')
            if len(new_phone) == 9:
                names_age[name]=new_phone
                print('Успешно изменено')
                print(names_age)
            else:
                print('Длина номер ровно 9 символов')
        else:
            print('Нет такого контакта') 

            
                    

































































































































