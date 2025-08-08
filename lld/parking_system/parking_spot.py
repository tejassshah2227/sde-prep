from vehicle import Vehicle
class ParkingSpot:
  def __init__(self, spot_number):
    self.spot_number = spot_number
    self.parked_vehicle = None
    self.vehicle_type = None
    
  def is_available(self) -> bool:
    return self.parked_vehicle is None
  
  def park_vehicle(self, vehicle: Vehicle):
    if self.is_available():
        self.parked_vehicle = vehicle  # Set the parked vehicle
        self.vehicle_type = vehicle.get_vehicle_type()  # Update the vehicle type
        print(f"Vehicle {vehicle.get_registration()} parked in spot {self.spot_number}")
    else:
        raise ValueError("Spot is already occupied")
  
  def unpark_vehicle(self):
    self.parked_vehicle = None
  
  def get_spot_number(self):
    return self.spot_number
  
  def get_parked_vehicle(self):
    return self.parked_vehicle
  
  def get_vehicle_type(self):
    return self.vehicle_type