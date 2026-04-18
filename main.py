class Passenger:
    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self.age = age

class Flight:
    def __init__(self, flight_number, departure, arrival, date):
        self.flight_number = flight_number
        self.departure = departure
        self.arrival = arrival
        self.date = date
        self.passengers = []

    def add_passenger(self, passenger):
        self.passengers.append(passenger)

class Ticket:
    def __init__(self, flight, passenger, seat_number):
        self.flight = flight
        self.passenger = passenger
        self.seat_number = seat_number

    def __str__(self):
        return f"Flight: {self.flight.flight_number}, Passenger: {self.passenger.name} {self.passenger.surname}, Seat Number: {self.seat_number}"

class BookingSystem:
    def __init__(self):
        self.flights = []
        self.passengers = []
        self.tickets = []

    def add_flight(self, flight):
        self.flights.append(flight)

    def add_passenger(self, passenger):
        self.passengers.append(passenger)

    def book_ticket(self, flight, passenger, seat_number):
        ticket = Ticket(flight, passenger, seat_number)
        self.tickets.append(ticket)
        flight.add_passenger(passenger)
        return ticket

    def print_tickets(self):
        for ticket in self.tickets:
            print(ticket)

system = BookingSystem()
flight1 = Flight("101", "Tashkent", "Moscow", "2024-09-16")
flight2 = Flight("102", "Tashkent", "New York", "2024-09-17")
system.add_flight(flight1)
system.add_flight(flight2)
passenger1 = Passenger("John", "Doe", 30)
passenger2 = Passenger("Jane", "Doe", 25)
system.add_passenger(passenger1)
system.add_passenger(passenger2)
ticket1 = system.book_ticket(flight1, passenger1, "A1")
ticket2 = system.book_ticket(flight2, passenger2, "B2")
system.print_tickets()