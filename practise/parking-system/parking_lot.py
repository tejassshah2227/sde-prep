from level import Level
from vehicle import Vehicle
class Parkinglot:
    def __init__(self, no_of_floors,no_of_spots):
        self.levels = []
        for i in range(no_of_floors):
            self.levels.append(Level(i, no_of_spots))
        
    def park_vehicle(self, vehicle):
        for level in self.levels:
            if level.park_vehicle(vehicle):
                return True
        return False
    
    def show_avaialbility(self):
        for level in self.levels:
            level.show_avaialbility()
    
    def unpark_vehicle(self, vehicle):
        for level in self.levels:
            if level.unpark_vehicle(vehicle):
                return True
        return False
            