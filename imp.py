# # Тернарный оператор
# # Генератор списков
# n = 5
# if n >=0:
#     print("Положительное")
# else:
#     print("Отрицательное")

# print("Положительное" if n>=0 else "Отрицательное")

# def grade(score):
#     return 'отлично' if score >=90 else 'Хорошо' if score >=75 else 'Удовлетворительно' if score >= 60 else 'неудовлетворительно'
# print(grade(79))

# numbers = [-2, -1, 0, 1, 2]
# sin = ['положительное' if n>0 else 'Отрицательное' if n<0 else 'ноль' for n in numbers]
# print(sin)

# temperature = -5 
# print(f"На улице {'тепло' if temperature > 0 else 'холодно'}")

bal = int(input())
balance = 0
def get_balance():
    return balance
def deposit (amount):
    global balance
    if amount > 0:
        balance += amount
        print(f"Пополнение на сумму: {amount} сом, текущий баланс: {balance} сом")
    else:
        print("Ошибка. Должно быть больше нуля")

def withdraw(amount):
    global balance
    if amount > 0:
        if amount <= balance:
            balance -= amount
            print(f"Снятие на сумму: {amount} сом, текущий баланс: {balance} сом")
        else:
            print("Ошибка. Недостаточно средств")
    else:
        print("Ошибка. Сумма должна быть больше нуля")






















































































