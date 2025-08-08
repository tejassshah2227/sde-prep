from vehicle_type import VehicleType
from vehicle import Vehicle
class Bike(Vehicle):
  def __init__(self, registration):
    Vehicle.__init__(self, VehicleType.BIKE, registration)
    