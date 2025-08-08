#https://github.com/ashishps1/awesome-low-level-design/blob/main/solutions/python/parkinglot/parking_lot_demo.py
#https://github.com/nikuamit/ParkingLot/blob/master/solution/parking_lot.py
from vehicle import Vehicle
from car import Car
from truck import Truck
from parking_lot import ParkingLot
class ParkingLotDemo:
    def run():
        parkinglot = ParkingLot(2,5)
        parkinglot.park_vehicle(Car("DUB100"))
        parkinglot.park_vehicle(Truck("DUB200"))
        parkinglot.display_availability()
        
        
        parkinglot.unpark_vehicle(Car("DUB100"))
        
        parkinglot.display_availability()
if __name__ == "__main__":
    ParkingLotDemo.run()