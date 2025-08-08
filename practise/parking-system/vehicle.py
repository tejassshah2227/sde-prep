from vehicle_type import VehicleType
class Vehicle:
    def __init__(self, vehicle_type, registration):
        self.vehicle_type = vehicle_type
        self.registration = registration
    
    def get_vehcile_type(self):
        return self.vehicle_type
    
    def get_registration(self):
        return self.registration
        