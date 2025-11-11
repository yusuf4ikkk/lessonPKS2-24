# def library_system(library):
#     taken_books = []

#     while True:
#         for d, p in library.items():
#             print(f"{d} — {p} экземпляра")
#         book_name = input("Введите название книги (или 'стоп' для выхода): ")
#         if book_name.lower() == 'стоп':
#             break

#         if book_name not in library:
#             print("Такой книги нет")
#         else:
#             if library[book_name] == 0:
#                 print("Эта книга закончилась")
#             else:
#                 library[book_name] -= 1
#                 taken_books.append(book_name)
#                 print(f"Вы взяли книгу: {book_name}")

#     print("\nСписок взятых книг:")
#     for book in taken_books:
#         print(book)



# library = {
#     "Гарри Поттер": 3,
#     "Властелин колец": 2,
#     "Три мушкетера": 2
# }

# library_system(library)

my_list = ['один', 'два', 'три', 'четыре', 'пять']
removed_item = my_list.pop(2)
print(my_list)         # ['один', 'два', 'пять']
























































































