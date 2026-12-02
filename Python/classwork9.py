
# Base class
class Vehicle:
    def __init__(self, vehicle_id, base_rate):
        self._vehicle_id = vehicle_id
        self._base_rate = base_rate

    def display_details(self):
        return "Vehicle ID: {}, Base Rate: {}".format(
            self._vehicle_id, self._base_rate
        )

    def rental_charge(self):
        return 0.0

# Car subclass
class Car(Vehicle):
    def __init__(self, vehicle_id, base_rate, num_seats):
        super().__init__(vehicle_id, base_rate)
        self.num_seats = num_seats

    def rental_charge(self):
        return self._base_rate * self.num_seats

# Bike subclass
class Bike(Vehicle):
    def __init__(self, vehicle_id, base_rate, bike_type):
        super().__init__(vehicle_id, base_rate)
        self.bike_type = bike_type

    def rental_charge(self):
        return self._base_rate * 0.5

# Polymorphism function
def calculate_rental(vehicle):
    return vehicle.rental_charge()

# Main program
car = Car("CAR001", 100.00, 4)
bike = Bike("BIKE001", 100.00, "Motorcycle")

# Display car details
print(car.display_details())
print("Number of Seats:", car.num_seats)
print("Car Rental Charge:", calculate_rental(car))

print()

# Display bike details
print(bike.display_details())
print("Bike Type:", bike.bike_type)
print("Bike Rental Charge:", calculate_rental(bike))
