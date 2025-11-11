tarif = {
    '3 часа': 150,
    '5 часов': 220,
    '7 часов': 330,
}

clients = {
    "Agent007": {'password': 'qwerty', 'balance': 300},
}

def register():
    print("Добро пожаловать в бойцовский клуб")
    name = input("Придумайте никнейм: ")
    passw = input("Придумайте пароль: ")
    if name not in clients:
        clients[name] = {'password': passw, 'balance': 0}
        print(f"Игрок {name} успешно добавлен!")
    else:
        print('Такой игрок уже есть!')

def login():
    def check_password(real, given):
        return real == given
    
    name = input("Введите логин: ")
    passw = input("Введите пароль: ")

    if name in clients and check_password(clients[name]['password'], passw):
        print("Добро пожаловать!")
        return name
    else:
        print("Неверные данные")
        return 

def choose_tarif(name):
    print("Доступные тарифы:")
    for i, price in tarif.items():
        print(f"{i}: {price} сом")

    choice = input("Выберите тариф: ").strip()

    if choice in tarif:
        price = tarif[choice]
        if clients[name]['balance'] >= price:
            clients[name]['balance'] -= price
            print(f"Тариф '{choice}' успешно оплачен. С вашего счёта списано {price} сом.")
            print(f"Остаток: {clients[name]['balance']} сом")
        else:
            print("Недостаточно средств")
    else:
        print("Такого тарифа нет!")

def deposit(name):
    try:
        bala = int(input("Введите сумму для пополнения: "))
        if bala > 0:
            clients[name]['balance'] += bala
            print(f"Пополнение на сумму {bala} сом. Текущий баланс: {clients[name]['balance']} сом")
        else:
            print("Ошибка. Сумма должна быть больше нуля")
    except ValueError:
        print("Ошибка: введите число")

def show_balance(name):
    print("Ваш счёт:", clients[name]['balance'], "сом")

def user_menu(name):
    while True:
        print("1 - Посмотреть баланс")
        print("2 - Пополнить счёт")
        print("3 - Выбрать тариф")
        print("4 - Выйти")
        choice = input("Выберите действие: ")

        if choice == '1':
            show_balance(name)
        elif choice == '2':
            deposit(name)
        elif choice == '3':
            choose_tarif(name)
        elif choice == '4':
            print(f"До свидания, {name}!")
            break
        else:
            print("Введите число от 1 до 4")


while True:
    print("\nВы были у нас раньше?")
    a = input("Да или Нет: ").title()

    if a == 'Да':
        user = login()
        if user:
            user_menu(user) 
    elif a == 'Нет':
        register()
    else:
        print("Введите только 'Да' или 'Нет'")
