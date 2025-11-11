a = input()
print(f"Привет, {a}!")

#
a = int(input)
b = a+1
print("Через год вам будет", b, "лет")
#
a = int(input())
b = int(input())
c = a * b
print("Площадь прямоугольника:", c )


#
a = 1378
b = "fjhgf"
c = 2.5
print(type(a))
print(type(b))
print(type(c))

#
a = "Диана"
print(len(a))

#
a = "Python is great"

if "Python" in a:
    print("Да, это про Python!")
else:
    print("Нет, это про Python!")


#
a = "иван Иванов"
b = a.title()
print(b)

#
text = ("а, е, ё, и, о, у, ы, э, ю, я")

kol_gl = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
count = 0

for char in text:
    if char in kol_gl:
        count += 1

print("Количество гласных:", count)


#
a = int(input())
if a % 2 == 0:
    print("Четное")
else:
    print("НЕчетное")

#
a = "замени пробелы на подчеркивание"
b = a.replace(" ", "_")
print(b)      

#
a = int(input())
if a == 0:
    print("Это ноль")
elif a > 0:
    print("Это положительное число")
else:
    print("Это отрицательное число")


a = int(input())
if a == 5:
    print("Отлично")
elif a == 4:
    print("Хорошо")
elif a == 3:
    print("Удовлетворительно")
elif a == 2 or a == 1:
    print("Плохо")


























