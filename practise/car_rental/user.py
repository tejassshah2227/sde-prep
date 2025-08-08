class User:
    def __init__(self, name, age, user_name, driving_license_number):
        self.name = name
        self.age = age
        self.user_name = user_name
        self.driving_license_number = driving_license_number
        self.rented_car = None
    
    def assign_car(self, car):
        print(f"{self.user_name} booked {car.make} {car.model}")
        self.rented_car = car
    
    def unassign_car(self):
        print(f"{self.name} returned {self.rented_car.make} {self.rented_car.model}")
        self.rented_car = None
      