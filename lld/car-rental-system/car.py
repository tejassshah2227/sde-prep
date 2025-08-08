class Car:
    def __init__(self, make, model, registration_number, price_per_day):
        self.make = make
        self.model = model
        self.registration_number = registration_number
        self.price_per_day = price_per_day
        self.user = None
        self._isAvailable = True
    
    def add_user_to_car(self, user):
        self.user = user
    
    def isAvailable(self):
        return self._isAvailable
    