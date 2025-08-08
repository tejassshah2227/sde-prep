class Car:
    def __init__(self, make, model,reg_number, car_type, rental_price):
        self.make = make
        self.model = model
        self.reg_number = reg_number
        self.car_type = car_type
        self.user = None
        self.rental_price= rental_price
        self.is_available = True
        
    def assign_user(self, user):
        self.user = user
        self.is_available = False
    
    def get_user(self):
        return self.user
    
    def return_(self):
        self.is_available = True
        self.user = None