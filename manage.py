products = [
    {"название": "футболка", "цена": 800,  "размер": "M",  "категория": "мужская"},
    {"название": "платье",   "цена": 1500, "размер": "L",  "категория": "женская"},
    {"название": "куртка",   "цена": 3500, "размер": "XL", "категория": "мужская"},
    {"название": "шорты",    "цена": 1200, "размер": "S",  "категория": "детская"},
    {"название": "джинсы",   "цена": 2200, "размер": "L",  "категория": "мужская"},
]

def show_all():
    if not products:
        print("Список товаров пуст.")
        return
    for i, p in enumerate(products, 1):
        print(f"{i}. {p['название'].title()} — цена: {p['цена']} , размер: {p['размер']}, категория: {p['категория']}")

def add_product():
    name = input("Название товара: ").strip()
    if not name:
        print("Название не может быть пустым.")
        return
    try:
        price = int(input("Цена целое число: ").strip())
        if price < 0:
            print("Цена не может быть отрицательной.")
            return
    except ValueError:
        print("Неверно.")
        return
    size = input("Размер: ").strip()
    category = input("Категория (мужская/женская/детская/): ").strip().lower()
    products.append({"название": name, "цена": price, "размер": size, "категория": category})
    print("Товар добавлен.")

def find_by_category():
    cat = input("Введите категорию для поиска: ").strip().lower()
    found = [p for p in products if p.get("категория","").lower() == cat]
    if not found:
        print("Товары в этой категории не найдены.")
    else:
        print(f"Товары в категории '{cat}':")
        for p in found:
            print(f"- {p['название'].title()} ({p['цена']})")

def find_most_expensive():
    if not products:
        print("Список товаров пуст.")
        return
    max_price = max(p["цена"] for p in products)
    expensive = [p for p in products if p["цена"] == max_price]
    print(f"Самая высокая цена: {max_price}. Товары с этой ценой:")
    for p in expensive:
        print(f"- {p['название'].title()}, размер {p['размер']}, категория {p['категория']}")

def filter_cheaper():
    try:
        limit = int(input("Показать товары дешевле (введите цену): ").strip())
    except ValueError:
        print("Неверный ввод цены.")
        return
    found = [p for p in products if p["цена"] < limit]
    if not found:
        print("Нет товаров дешевле заданной цены.")
    else:
        print(f"Товары дешевле {limit}:")
        for p in found:
            print(f"- {p['название'].title()} — {p['цена']}")

def increase_prices(percent=5):
    if not products:
        print("Список товаров пуст.")
        return
    for p in products:
        p["цена"] = int(round(p["цена"] * (1 + percent/100.0)))
    print(f"Цены всех товаров увеличены на {percent}%.")
    
def main():
    while True:
        print("\nМеню:")
        print("1. Показать все товары")
        print("2. Добавить новый товар")
        print("3. Найти товары по категории")
        print("4. Найти самый дорогой товар")
        print("5. Отфильтровать товары дешевле заданной цены")
        print("6. Поднять цену всем товарам на 5%")
        print("7. Выйти из программы")
        choice = input("Выберите пункт (1-7): ").strip()
        if choice == "1":
            show_all()
        elif choice == "2":
            add_product()
        elif choice == "3":
            find_by_category()
        elif choice == "4":
            find_most_expensive()
        elif choice == "5":
            filter_cheaper()
        elif choice == "6":
            increase_prices(5)
        elif choice == "7":
            print("Выход. До свидания!")
            break
        else:
            print("Неверный выбор. Введите число от 1 до 7.")


main()
