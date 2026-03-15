# Base class
class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental(self, days):
        return self.rental_rate * days


# Car class
class Car(Vehicle):
    def __init__(self, model, rental_rate, seats):
        super().__init__(model, rental_rate)
        self.seats = seats

    def calculate_rental(self, days):
        return self.rental_rate * days


# Bike class
class Bike(Vehicle):
    def __init__(self, model, rental_rate, engine_cc):
        super().__init__(model, rental_rate)
        self.engine_cc = engine_cc

    def calculate_rental(self, days):
        return self.rental_rate * days


# Truck class
class Truck(Vehicle):
    def __init__(self, model, rental_rate, load_capacity):
        super().__init__(model, rental_rate)
        self.load_capacity = load_capacity

    def calculate_rental(self, days):
        return self.rental_rate * days


# Creating objects
car = Car("Toyota", 2000, 5)
bike = Bike("Yamaha", 500, 150)
truck = Truck("Tata", 4000, "10 Tons")

days = 3

vehicles = [car, bike, truck]

# Polymorphism
for v in vehicles:
    print(v.model, "Rental Cost:", v.calculate_rental(days))
