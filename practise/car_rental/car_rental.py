from car import Car
from user import User
from reservation import Reservation
from payment import Payment
from  reservation_type import ReservationType
class CarRental:
    def __init__(self):
      
        self.cars = []
        self.users = []
        self.reservations = []
    
    def add_cars_to_fleet(self, make, model,reg_number, car_type, price_per_day):
        car = Car(make, model, reg_number, car_type, price_per_day)
        self.cars.append(car)
        return car
    
    def show_cars(self):
        for car in self.cars:
            print(f"Car={vars(car)}")
    
    def search_by_type(self, car_type):
        for car in self.cars:
            if car.car_type == car_type and car.is_available:
                print(f"Available: {car.make} {car.model}")
                return car
        print(f"No car available for type:{car_type}")
        return None
    
    def add_user_to_system(self, name, age, username, dl_number):
        user = User(name, age, username, dl_number)
        self.users.append(user)
        return user
    
    def book_car(self, user, car_to_book):
        if car_to_book.is_available and user.rented_car is None:
            print(f"{user.name} is booking {car_to_book.make} {car_to_book.model}")
            if user.rented_car is not None or car_to_book.user is not None:
                print("Something went wrong")
                return None
            user.assign_car(car_to_book)
            car_to_book.assign_user(user)
            
            payment_info = Payment(200,"CARD")
            reservation = Reservation(car_to_book, user, payment_info, ReservationType.BOOKED)
            self.reservations.append(reservation)
            return reservation
    
    def return_car(self, user):
        if user.rented_car is None:
            return False
        print(f"{user.name} wants to return car")
        user.rented_car.return_()
        user.unassign_car()
       