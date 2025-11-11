# Исключение - try expert
while True:
    try:
        a = int(input("Первое:"))
    except ValueError:
        print("Вводите только число")
        continue
    simbol = input("Символ")
    try:
        b = int(input("Первое: "))
    except ValueError:
        print("Вводите только числа")
        continue
    if simbol == "/":
        try:
            print(a/b)
        except ZeroDivisionError:
            print("Делить на ноль нельзя")
    
    elif simbol == "+":
        print(a+b)
    else:
        print('Введите только + / * -')
    

























































