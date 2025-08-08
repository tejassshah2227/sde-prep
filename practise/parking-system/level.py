from typing import List
from parking_spot import ParkingSpot
from vehicle import Vehicle
class Level:
    def __init__(self, floor_num, no_of_spots):
        self.floor_num = floor_num
        self.parking_spots: List[ParkingSpot] = [ParkingSpot(i) for i in range(no_of_spots)]
    
    def park_vehicle(self, vehicle):
        for spot in self.parking_spots:
            if spot.is_avl:
                #print(f"Parking available at {spot.spot_number}")
                spot.park_vehicle(vehicle)
                return True
            else:
                print(f"{spot.spot_number} is occupied")
        return False
    
    def show_avaialbility(self):
        print(f"Level {self.floor_num}:")
        for spot in self.parking_spots:
            print(f"\tspot {spot.spot_number}: {'Available' if spot.is_avl else 'Occupied'}")
    
    def unpark_vehicle(self, vehicle):
        for spot in self.parking_spots:
            if not spot.is_avl and spot.get_parked_vehicle().get_registration() == vehicle.get_registration():
                spot.unpark_vehicle()
                return True
        return False