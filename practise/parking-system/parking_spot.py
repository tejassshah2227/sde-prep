from vehicle import Vehicle
class ParkingSpot:
    def __init__(self, spot_number):
        self.spot_number = spot_number
        self.is_avl = True
        self.vehicle = None

    def park_vehicle(self, vehicle):
        print(f"Parking {vehicle.get_registration()} at {self.spot_number}")
        self.vehicle = vehicle
        self.is_avl = False
    
    def get_parked_vehicle(self):
        return self.vehicle
    
    def unpark_vehicle(self):
        print(f"Removed {self.vehicle.get_registration()} at {self.spot_number}")
        self.vehicle = None
        self.is_avl = True
        