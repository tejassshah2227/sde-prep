from typing import List
from parking_spot import ParkingSpot
from vehicle import Vehicle

class Levels:
    # def __init__(self, floorNum, no_of_spots):
    #     self.#print(f"parking spots: {self.parking_spots}") = floorNum
    #     self.parking_spots: List[ParkingSpot] = [ParkingSpot(i) for i in range(no_of_spots)]
        #print(f"parking spots: {self.parking_spots}")
    
    def __init__(self, floor_num, no_of_spots):
        self.floor = floor_num
        self.parking_spots = [ParkingSpot(i) for i in range(no_of_spots)]
        #print(f"parking spots: {self.parking_spots}")
        
    def park_vehicle(self, vehicle: Vehicle):
        for spot in self.parking_spots:
            print(f"Checking spot {spot.spot_number}... {spot.get_vehicle_type()} , {vehicle.get_vehicle_type()}")
            if spot.is_available():
                print(f"Parking vehicle {vehicle} in spot {spot.spot_number}")
                spot.park_vehicle(vehicle)
                return True
            else:
                print(f"spot {spot.spot_number} is occupie")
        print(f"No available spots for vehicle {vehicle}")
        return False

    def unpark_vehicle(self, vehicle: Vehicle):
        for spot in self.parking_spots:
            print("Check available: ", spot.is_available(), spot.get_parked_vehicle(), vehicle, vehicle.get_registration())
            if not spot.is_available() and spot.get_parked_vehicle().get_registration() == vehicle.get_registration():
                print("here2")
                spot.unpark_vehicle()
                return True
            return False

    def show_availability(self):
        print(f"\n\nShowing availability \n\nLevel {self.floor} Availability:")
        for spot in self.parking_spots:
            print(f"Spot {spot.get_spot_number()}: {'Available' if spot.is_available() else 'Occupied'}")