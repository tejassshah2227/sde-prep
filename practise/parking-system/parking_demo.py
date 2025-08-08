from parking_lot import Parkinglot
from vehicle_type import VehicleType
from vehicle import Vehicle


class ParkingDemo:
    def run(self):
        parking_lot = Parkinglot(2, 2)
        vehicle = Vehicle(VehicleType.CAR, "201-25031")
        vehicle2 = Vehicle(VehicleType.CAR, "201-250")
        status1= parking_lot.park_vehicle(vehicle)
        print(f"staus of park_vehicle: {status1}")
        status2 = parking_lot.park_vehicle(vehicle2)
        print(f"staus of park_vehicle: {status2}")
        parking_lot.show_avaialbility()
        status3 = parking_lot.unpark_vehicle(vehicle)
        print(f"\n\nstaus of unpark_vehicle: {status3}")
        parking_lot.show_avaialbility()
        vehicle3 = Vehicle(VehicleType.CAR, "201-199")
        status2 = parking_lot.park_vehicle(vehicle2)
        parking_lot.show_avaialbility()
        
demo = ParkingDemo()
demo.run()