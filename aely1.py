class AirTravel:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
        self.flights = []

    def add_flight(self, flight_name, quantity):
        new_flight = {'name': flight_name, 'quantity': quantity}
        self.flights.append(new_flight)
        print(f"Рейс {flight_name} успешно добавлен с {quantity} местами.")

    def del_flight(self, flight_name):

        for flight in self.flights:
            if flight['name'] == flight_name:
                self.flights.remove(flight)
                print(f"Рейс {flight_name} успешно удален.")
                return
        print(f"Рейс {flight_name} не найден.")

    def show_flights(self):
        if not self.flights:
            print("Нет доступных рейсов.")
            return
        print("Список рейсов:")
        for flight in self.flights:
            flight_name = flight['name']
            print(f"Рейс: {flight_name}, Количество мест: {flight['quantity']}")

    def deposit(self, flight_name, amount):
        for flight in self.flights:
            if flight['name'] == flight_name:
                if flight['quantity'] >= amount:
                    flight['quantity'] -= amount
                    print(f"Покупка {amount} билетов на рейс {flight_name} успешно завершена.")
                    return
                else:
                    print(f"Недостаточно мест на рейс {flight_name} для покупки {amount} билетов.")
                    return
        print(f"Рейс '{flight_name}' не найден.")

airline = AirTravel("AirYSF", 100)
airline.add_flight("Бишкек-Ташкент", 50)
airline.add_flight("Бишкек-Москва", 30)
airline.show_flights()
airline.deposit("Бишкек-Москва", 10)
airline.deposit("Бишкек-Ташкент", 60)
airline.del_flight("Бишкек-Москва") 
airline.show_flights()


















































