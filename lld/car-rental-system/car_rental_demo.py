import sys
from car_rental import CarRental
from datetime import date, timedelta
class CarRentaldemo:
    def run(self):
        
        car_rental  = CarRental()
        user1 = car_rental.register_user(123,"Tejas", "abc@gmail.com", "DL123")
        user2 = car_rental.register_user(321,"michael", "xyz@gmail.com", "DL123")
        user3 = car_rental.register_user(231,"dave", "pqr@gmail.com", "DL123")
        car_rental.show_registered_users()
        
        car_rental.add_car_to_fleet("BMW", "320", "201D1234", 75)
        car_rental.add_car_to_fleet("audi", "a1", "191D12", 75)
        car_rental.add_car_to_fleet("merc", "c-class", "21D422", 75)
        car_rental.show_cars_in_fleet()
        
        start_date = date.today()
        end_date = start_date + timedelta(days=3)
        available_car = car_rental.search_car("BMW", "320")
        
        if available_car is None:
            print("car not available1")
            sys.exit(0)
        
        selected_car = available_car
        car_rental.make_a_reservation(user1, selected_car, start_date, end_date)
        
        print("After reservation")
        car_rental.show_registered_users()
        car_rental.show_cars_in_fleet()
        
        available_car = car_rental.search_car("BMW", "320")
        
        
        
rental_demo = CarRentaldemo()
rental_demo.run()