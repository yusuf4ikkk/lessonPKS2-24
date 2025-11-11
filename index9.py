class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def borrow(self):
        if self.is_available:
            self.is_available = False
            return self.is_available
        
    def return_book(self):
        self.is_available = True
        return self.is_available
    
    def info(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}, Доступность: {self.is_available}"
    
book1 = Book('Война и мир', "Лев Толстой", 1867)
# book1.borrow()
# print(book1.info())
# book1.return_book()
# print(book1.info())


class BankAccount():
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        

    def deposit(self, amount):
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.balance += amount
        print(f"{self.owner} пополнил счет на {amount}сом, ваш баланс: {self.balance}сом")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостаточно средств")
            return
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.balance -= amount
        print(f"{self.owner} снял со счета {amount}сом, ваш баланс: {self.balance}сом")
    
    def info(self):
        print(f"Владелец: {self.owner}, Счет: {self.balance}")

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []
    
    def open_account(self, owner):
        account = BankAccount(owner)
        self.accounts.append(account)
        print(f"Открыт счет на мия {owner} в банке {self.name}")
        return account
    def find_account(self, owner):
        for acc in self.accounts:
            if acc.owner == owner:
                return acc
        print(f"Не найден {owner}")
        return None

    def transfer(self, from_owner, to_owner, amount):
        from_acc = self.find_account(from_owner)
        to_acc = self.find_account(to_owner)
        if not from_acc or not to_acc:
            print("Перевод невозможен")
            return
        if from_acc.balance < amount:
            print("Недостаточно средств")
            return
        from_acc.withdraw(amount)
        to_acc.deposit(amount)
        print(f"Перевод {amount}сом от {from_owner} к {to_owner}выполнен")



bank = Bank('PKS-Bank')
acc1 = bank.open_account("Aijan")
acc2 = bank.open_account("Denis")
bank.find_account('Denis')
acc1.deposit(3000)
acc2.deposit(9000)
acc2.deposit(1200)
acc1.info()
acc2.info()
bank.transfer('Denis', 'Aijan', 3200)
acc1.info()
acc2.info()

