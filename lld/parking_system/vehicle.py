class Vehicle:
    def __init__(self, type_of_vehicle, registration):
      self.type_of_vehicle = type_of_vehicle
      self.registration = registration
    
    def get_vehicle_type(self):
        return self.type_of_vehicle
    
    def get_registration(self):
      return self.registration