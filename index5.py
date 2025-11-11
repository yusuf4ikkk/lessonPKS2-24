# Функции - это кусочек  кода который мы можем написать один раз и использовать множество раз
# она помогает:
# 1) не повторять один и тот же код
# 2) делает программу аккуратнее и понятнее
# 3)Удобно передавать данные внутрь и получать результат
# Функции бывают двух видов:
#     1) Встроенные функции print(), input(), type(), len(), list(), dict() и т.п
#     2)пользовательские функции, те функции которые мы пишем через def, они бывают с аргументами и без аргументов



# def HelloPrint():
#     return 'Hello world'


# print(HelloPrint())




# def HelloPrint(name):
#     return (f"Hello world {name}")

# print(HelloPrint("Диана"))



def MyMine(num1, simbol, num2):
    while True:
        if simbol == "+":
            return num1+num2
        elif simbol == "-":
            return num1-num2
        elif simbol == "*":
            return num1*num2
        elif simbol == "/":
            return num1/num2
        elif simbol == "//":
            return num1//num2
        elif simbol == "**":
            return num1**num2
        elif simbol == "%":
            return num1%num2
        
a = int(input('Первое: '))
s = input("Символ: ")
b = int(input("Второе: "))
print(MyMine(a,s,b))










































