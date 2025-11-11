library = {
    "Роман": {"Война и мир": "Толстой", "Преступление наказание": "Достоевский"},
    "Фантастика": {"Мастер и Маргарита": "Булгаков"},
    "Поэзия": {"Евгений Онегин": "Пушкин"}
}

req = int(input("1. Показать библиотеку\n2. Добавить книги\n3. Удалить книгу\n4. Найти книгу\n5. Показать книги автора\n6. Показать количество книг в библиотеке\nВыберите действие: "))
if req == 1:
    for category, books in library.items():
        print(f"\nКатегория: {category}")
        for book, author in books.items():
            print(f"Книга: {book}")
            print(f"Автор: {author}")
elif req == 2:
    new_category = input("Введите категорию книги: ")
    new_book = input("Введите название книги: ")
    new_author = input("Введите имя автора книги: ")

    if new_category in library:
        library[new_category][new_book] = new_author
        print("Книга успешно добавлена!")

        print(f"\nКатегория: {new_category}")
        for book_title, book_author in library[new_category].items():
            print(f"Книга: {book_title}")
            print(f"Автор: {book_author}")
    else:
        print("Такой категории нет.")


elif req == 3:
    category = input("Введите категорию книги для удаления: ")
    book = input("Введите название книги для удаления: ")
    if category in library:
        if book in library[category]:
            del library[category][book]
            print(f"Книга '{book}' удалена из категории '{category}'.")
    else:
        print('Введите корректно')

elif req == 4:
    book_find = input("Введите название книги для поиска: ")
    for category, books in library.items():
        if book_find in books:
            author = books[book_find]
            print(f"Книга '{book_find}' найдена")
            print(f"Автор: {author}")
            print(f"Категория: {category}")

elif req == 5:
    aauthor = input('Введите имя Автора: ')
    found = False
    for category, books in library.items():
        for book, author in books.items():
            if author == aauthor:
                print(f"Категория: {category}")
                print(f"Книга: {book}")
                found = True
    if not found:
        print('Нет такого Автора')

elif req == 6:
    sum_books = 0
    for books in library.values():
        sum_books += len(books)

        print(f"Общее количество книг в библиотеке: {sum_books}")
















































