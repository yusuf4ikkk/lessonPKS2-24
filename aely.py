
class Animal:
    def __init__(self, name, age, color, gender ):
        self.name = name
        self.__age = age
        self.color = color
        self.gender = gender
        

    @property
    def age(self):
        return self.__age
    def set_name(self, new_name):
        self.name = new_name
    @ age.setter
    def age(self, newage):
        if newage > 0 and newage < 20:
            self.__age = newage
        
    def info(self):
        print(f" {self.name} Возраст: {self.__age} Цвет: {self.color} Пол: {self.gender}")


class Cat(Animal):
    def mau(self):
        print("Мяу-мяу")

class Dog(Animal):
    def gav(self):
        print("gav-gav")


cat1 = Cat('Felix', 2, 'Черный', 'Самец')
dog1 = Dog('Bobik', 3, 'Серая', 'Самец')
cat1.age = 19
cat1.info()
dog1.info()




class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def buy(self, amount):
        if amount > self.quantity:
            print("Недостаточно средств")
            return
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.quantity -= amount
        print(f"Остаток товара: {self.quantity} штук")

    def info(self):
        print(f"Название: {self.name}, Количество: {self.quantity}")

class FoodProduct(Product):
    def __init__(self, name, price, quantity, expiration_date):
        super().__init__(name, price, quantity)
        self.show_expiration = expiration_date


    def show_expiration(self):
        print(f"Товар: {self.name}, Срок годности до: {self.expiration_date}")
        

class ElectronicsProduct(Product):
    def __init__(self, name, price, quantity, warranty_years):
        super().__init__(name, price, quantity)
        self.warranty_years = warranty_years


    def show_warranty(self):
        print(f"Товар: {self.name}, Срок гарантии: {self.warranty_years}")

bread = FoodProduct('Хлеб'25, 10, "25.11.2025")
laptop = ElectronicsProduct('Ноутбук acer', 55000, 4, "1")

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             