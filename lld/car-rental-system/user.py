class User:
    def __init__(self, id, name, email, drivers_license):
        self.id = id
        self.name = name
        self.email = email
        self.drivers_license = drivers_license
        self.rented_car = None
        
    def get_email(self):
        return self.email
    
    def get_name(self):
        return self.name
    
    def get_drivers_license(self):
        return self.drivers_license
    
    def get_rented_car(self):
        return self.rented_car
    
    def rent_a_car(self, car):
        self.rented_car = car