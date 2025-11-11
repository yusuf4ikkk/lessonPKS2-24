# # Новая тема: Работа  с файлами
# # mode - режим:
# # r - read - чтение
# # w - write - писать - создание нового файла, старый очищает
# # a - append - добавлять
# # x - создание новорого файла, но если есть такая то вызов ошибка
# # b - binary - используется вместе с rb и wb
# # t - текстовый режим по умолчанию
# # open() функция во круг которого все крутится
# # file = open("имя файла", "режим")
# with open('data.txt', 'w', encoding='utf-8') as file:
#     file.write('сегодня ПКС-2-24 сидят на уроке\n')
#     file.write('Марсель бешенный\n')


 

# with open('sab.txt', 'r', encoding='utf-8') as file:
#     file.write("Я Сабинина мама\n")   
#     file.write('а я Миленина отец\n')  

# Создай программу которая:
while True:

    print("""
        1.Добавляет заметку в файл
        2.показвает все заметки
        3.Ищет заметку по слову 
        4.заканчивает работу по выбору пользователя""")
    
    choice = input("Выбор: ")

    if choice == '1':
        note = input("Заметка: ")
        with open('spi.txt', 'w', encoding='utf-8') as file:
            file.write(f"{note}\n")


    elif choice == '2':
        with open('spi.txt', 'r', encoding='utf-8') as file:
            print(file.read())

    elif choice == '3':
        keyword = input("Слово: ")
        with open('spi.txt', 'r', encoding='utf-8') as file:
            for line in file:
                if keyword.lower() in line.lower():
                    print("Найдено:", line.strip())
                else:
                    print("нет такой заметки")

    elif choice == '4':
        break

    else:
        print("Неверный ввод")


