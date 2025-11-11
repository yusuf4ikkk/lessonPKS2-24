# ООП - объектно ориентированное программирование
#     Наследование
#     Инкапсуляция
#     Полиморфизм
#     Абстракция
class Cat: # название класса
    def __init__(self, name, age): # конструктор класса
        # магический метод init через два нижних подчеркивания с начала и в конце, обязательно внутри скобок self
        self.name = name
        self.age = age
    def info(self):
        return f"{self.name} {self.age}"

cat1 = Cat('Felix', 2)  #создание экземпляра / экземпляр класса
print(cat1.info())
##################
cat1_brand = 'Toyota'
cat1_year = 2020
cat2_brand = 'Kia'
cat2_year = 2018

def start_car(brand, year):
    print(f"{brand} стартанула, а она {year}")

start_car(cat1_brand, cat1_year)
start_car(cat2_brand, cat2_year)
######### ООП пример
class Car:
    def __init__(self, brand, year, speed):
        self.brand = brand
        self.year = year
        self.speed = speed
        self.is_going = False

    def car_is_start(self, kmH):
        self.speed +=kmH
        self.is_going = True

    def car_is_stop(self):
        self.speed = 0
        self.is_going = False

    def info(self):
        print(f"Бренды: {self.brand} Год: {self.year} Скорость: {self.speed}km/h, Идёт: {self.is_going}")

car1 = Car('BMW', 2020, 0)
car1.car_is_start(50)
car1.car_is_start(20)
car1.car_is_stop()
car1.info()
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            

















































































































































