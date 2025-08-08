from typing import List
from levels import Levels
from vehicle import Vehicle
from parking_spot import ParkingSpot
class ParkingLot:
    _instance = None
    def __init__(self, no_of_floors, no_of_spots):
        self.levels = []
        for i in range(no_of_floors):
            self.levels.append(Levels(i, no_of_spots))

    def park_vehicle(self, vehicle):
        for level in self.levels:
            if level.park_vehicle(vehicle):
                return True
        return False
    
    def unpark_vehicle(self, vehicle: Vehicle) -> bool:
        for level in self.levels:
            if level.unpark_vehicle(vehicle):
                return True
        return False

    def display_availability(self) -> None:
        for level in self.levels:
            level.show_availability()
            
            
        class Parling Lot:
            