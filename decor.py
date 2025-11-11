# Декораторы добовляют функционалность в существующий код
# Декоратор = это паттерн програмирования, который позволяет добовлять новый функционал к нашей сущ.функции

# функция - это объект
def great():
    print("Привет")

hello = great
hello()
######
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(func):
    message = func('Hello PKS-2-24')
    print(message)

speak(shout) # делает буквы большими
speak(whisper) # делает буквы маленькими


def inc(x):
    return x+1

def dec(x):
    return x-1

def operate(func, x):
    result = func(x)
    return result


print(operate(inc, 6))
print(operate(dec, 8))


# Декораторы добовляют функционалность в существующий код
# Декоратор = это паттерн програмирования, который позволяет добовлять новый функционал к нашей сущ.функции

# функция - это объект
def great():
    print("Привет")

hello = great
hello()
######
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(func):
    message = func('Hello PKS-2-24')
    print(message)

speak(shout) # делает буквы большими
speak(whisper) # делают буквы маленькими



def inc(x):
    return x+1

def dec (x):
    return x-1

def operate(func, x):
    result = func(x)
    return result

print(operate(inc, 6))
print(operate(dec, 8))

######
def oute():
    def inner():
        print('Я функция внутри')
    return inner
# oute - возрощает другую функию
newFunc = oute()
newFunc()
######
def before_after(func):
    def wrapper():
        print("Перед вызовом")
        func()
        print("После вызова")
    return wrapper

@before_after
def say_Hi():
    print("Привет друг")

say_Hi()

# Декораторы добовляют функционалность в существующий код
# Декоратор = это паттерн програмирования, который позволяет добовлять новый функционал к нашей сущ.функции

# функция - это объект
def great():
    print("Привет")

hello = great
hello()
######
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(func):
    message = func('Hello PKS-2-24')
    print(message)

speak(shout) # делает буквы большими
speak(whisper) # делают буквы маленькими



def inc(x):
    return x+1

def dec (x):
    return x-1

def operate(func, x):
    result = func(x)
    return result

print(operate(inc, 6))
print(operate(dec, 8))

######
def oute():
    def inner():
        print('Я функция внутри')
    return inner
# oute - возрощает другую функию
newFunc = oute()
newFunc()
######
def before_after(func):
    def wrapper():
        print("Перед вызовом")
        func()
        print("После вызова")
    return wrapper

@before_after # Декораторы
def say_Hi():
    print("Привет друг")

say_Hi()

######
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Вызов функции {func.name} с аргументом {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result
    return wrapper

@logger
def add(*args, **kwargs):
    return sum(args) + sum(kwargs.values())

add(5,10,5)
add(a=5, b=8)




# Декораторы добовляют функционалность в существующий код
# Декоратор = это паттерн програмирования, который позволяет добовлять новый функционал к нашей сущ.функции

# функция - это объект
def great():
    print("Привет")

hello = great
hello()
######
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(func):
    message = func('Hello PKS-2-24')
    print(message)

speak(shout) # делает буквы большими
speak(whisper) # делают буквы маленькими



def inc(x):
    return x+1

def dec (x):
    return x-1

def operate(func, x):
    result = func(x)
    return result

print(operate(inc, 6))
print(operate(dec, 8))

######
def oute():
    def inner():
        print('Я функция внутри')
    return inner
# oute - возрощает другую функию
newFunc = oute()
newFunc()
######
def before_after(func):
    def wrapper():
        print("Перед вызовом")
        func()
        print("После вызова")
    return wrapper

@before_after # Декораторы
def say_Hi():
    print("Привет друг")

say_Hi()

######
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Вызов функции {func.name} с аргументом {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result
    return wrapper

@logger
def add(*args, **kwargs):
    return sum(args) + sum(kwargs.values())

add(5,10,5)
add(a=5, b=8)

######

# @property - это встроенный декоратор
    # getter
    # setter
    # deleter
# позволяет нам оброщаться к методу как к обычному полю атрибута

# база @property
class Circle:
    def init(self, radius):
        self,_radius = radius

    def get_area(self):
        return 3.14 * self._radius ** 2
    
c = Circle(5)
print(c.get_area())

###### с декаторами @property
class Circle:
    def init(self, radius):
        self._radius = radius

    @property
    def area(self):
        return 3.14*self._redius ** 2
    

    c = Circle(5)
    print(c.area)  