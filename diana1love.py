usl = """
1. Посмотреть все книги
2. Добавить новую книгу
3. Удалить книгу по названию
4. Взять книгу (меняется статус на выдана)
5. Вернуть книгу (меняет статус на доступно)
6. Показать все доступные книги
7. Выйти.
"""
library = {
    'Война и мир': ["Л. Толстой", "Доступна"],
    "Преступление и наказание": ["Ф. Достоевский", "Доступна "],
    "Мастер и Маргарита": ["М. Булгаков", "Доступна"]
}
while True:
    print(usl)
    a = int(input("Выберите действие: "))
    if a == 1:
        for i in library:
            print(f"Название: {i}, Автор: {library[i][0]}, Статус: {library[i][1]}")
    elif a == 2:
        name = input("Введите название книги: ")
        author = input("Введите автора книги: ")
        library[name] = [author, "Доступно"]
        print("Книга добавлена")
    elif a == 3:
        name = input('Введите название книги')
        if name in library:
            del library[name]
            print('Книга удалена')
        else:
            print('Книга не найдена')
    elif a == 4:
        name = input('Введите название книги которую хотите взять: ')
        if name in library and library [name][1] == 'Доступно':
            library[name][1] = 'Выдана'
            print('Вы взяли книгу')    
        else:
            print('Книга не найдена')
    elif a == 5:
        name = input("Введите название книги для возврата: ")
        if name in library and library[name][1] == "Выдано":
            library[name][1] = "Доступно"
        else:
            print('Книга не найдена')
    elif a == 6:
        for i in library:
            if library[i][1] == 'Доступно':
                print(f"Название {i}, Автор: {library[i][0]}, Статус: {library[i][1]}")
    elif a == 7:
        print('Выход из программы')
        break
    else:
        print('Неверный выбор. Попробуйте снова')















