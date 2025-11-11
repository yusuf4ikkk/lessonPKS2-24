class BankAccount:
    def __init__(self, owner, pin_code, balance=0):
        self.__owner = owner
        self.__pin_code = pin_code
        self.__balance = balance

    def get_balance(self, pin):
        if pin == self.__pin_code:
            return self.__balance
        else:
            print("Пин-код неверный")

    def deposit(self, dengi):
        if dengi > 0:
            self.__balance += dengi
            print(f"Ваш депозит: {dengi} успешно добавлен. Текущий баланс: {self.__balance}")
        else:
            print("Сумма депозита должна быть положительной.")

    def withdraw(self, dengi, pin):
        if pin == self.__pin_code:
            if dengi <= self.__balance:
                self.__balance -= dengi
                print(f"Вы сняли {dengi}. Ваш текущий баланс: {self.__balance}")
            else:
                print("Недостаточно средств для снятия.")
        else:
            print("Неверный пин-код.")

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin_code:
            if old_pin != new_pin:
                self.__pin_code = new_pin
                print(f"Ваш пин успешно изменен на {new_pin}.")
            else:
                print("Новый пин не может быть таким же, как старый.")
        else:
            print("Неверный старый пин-код.")

    def info(self):
        print(f"Владелец: {self.__owner}, Баланс: {self.__balance}")


account = BankAccount("Мухаммедюсуф Орунбеков", 1712, 1000)

print(account.get_balance(1712)) 

account.deposit(500)  

account.withdraw(300, 1712)
account.change_pin(1712, 2007)
account.info()
        














































