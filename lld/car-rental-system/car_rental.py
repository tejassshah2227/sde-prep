from typing import List, Dict
from car import Car
from reservation import Reservation
from user import User
import uuid
class CarRental:
    def __init__(self):
        self.cars: List[Car] = []
        self.users: Dict[int, User] = {}
        self.reservations = {}
    
    def register_user(self, id, name, age, drivers_license):
        user = User(id, name, age, drivers_license)
        self.users[id] = user
        return user
    
    def show_registered_users(self):
        print("\n\nUsers:")
        for user in self.users.values():
            print(vars(user))
    
    def add_car_to_fleet(self, make, model, registration_number, price_per_day):
        car = Car(make, model, registration_number,price_per_day)
        self.cars.append(car)
 
    def show_cars_in_fleet(self):
        print("\n\nAvailable cars:")
        for car in self.cars:
            print(vars(car))
    
    def search_car(self, make, model):
        for car in self.cars:
            if car.make == make and car.model == model and car.isAvailable():
                print(f"{car.make} {car.model} is available")
                return car
            
        print(f"{make} {model} is not available")
        return None
    
    def make_a_reservation(self, customer, car, startDate, endDate):
        if customer.id not in self.users.keys():
            print("customer not valid")
            return False
        reservation_id = self.generate_reservation_id()
        print(f"reservation_id: {reservation_id}")
        reservation = Reservation(reservation_id, customer, car, startDate, endDate)
        
        self.reservations[reservation_id] = reservation
        customer.rent_a_car(car)
        car.add_user_to_car(customer)
        car._isAvailable = False
    
    def generate_reservation_id(self):
        return "RES" + str(uuid.uuid4())[:8].upper()