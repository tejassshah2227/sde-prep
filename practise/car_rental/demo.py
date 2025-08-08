'''
The car rental system should allow customers to browse and reserve available cars for specific dates.
Each car should have details such as make, model, year, license plate number, and rental price per day.
Customers should be able to search for cars based on various criteria, such as car type, price range, and availability.
The system should handle reservations, including creating, modifying, and canceling reservations.
The system should keep track of the availability of cars and update their status accordingly.
The system should handle customer information, including name, contact details, and driver's license information.
The system should handle payment processing for reservations.
The system should be able to handle concurrent reservations and ensure data consistency.

'''

from car_rental import CarRental
from car_type import CarType
from user import User
car_rental = CarRental()
bmw = car_rental.add_cars_to_fleet("BMW", "520","201D-123",CarType.SALOON, 20),

audi = car_rental.add_cars_to_fleet("Audi", "a1","211D-167",CarType.HATCHBACK, 30)

toyota = car_rental.add_cars_to_fleet("Toyota", "corolla","11D-145",CarType.HATCHBACK, 25)

car_rental.show_cars()

tejas = car_rental.add_user_to_system("Tejas","30", "tejasshah2227", "551479106")
sayali = car_rental.add_user_to_system("Sayali","30", "sayali2227", "12345")
test_user = car_rental.add_user_to_system("test","30", "test2227", "2354152")

print("\nsearch by Type\n\n")
searched_model = car_rental.search_by_type(CarType.HATCHBACK)
if searched_model is not None:
    print(f"Following cars available: {vars(searched_model)}")
    reservation1 =car_rental.book_car(tejas, searched_model)
    print(vars(reservation1))
    
print("\nsearch by Type\n\n")
searched_model = car_rental.search_by_type(CarType.HATCHBACK)
if searched_model is not None:
    print(f"Following cars available: {vars(searched_model)}")
    reservation2= car_rental.book_car(sayali, searched_model)
    print(vars(reservation2))
    
print("\nsearch by Type\n\n")
searched_model = car_rental.search_by_type(CarType.HATCHBACK)
if searched_model is not None:
    print(f"Following cars available: {vars(searched_model)}")
    reservation3 = car_rental.book_car(test_user, searched_model)
    print(vars(reservation2))

car_rental.return_car(tejas)


print("\nsearch by Type\n\n")
searched_model = car_rental.search_by_type(CarType.HATCHBACK)
if searched_model is not None:
    print(f"Following cars available: {vars(searched_model)}")
    reservation3 = car_rental.book_car(test_user, searched_model)
    print(vars(reservation2))
#make, model,reg_number, car_type