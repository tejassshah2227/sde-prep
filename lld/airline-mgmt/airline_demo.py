from passanger import Passanger
from flight import Flight
from airline_mgmt import AirlineManagment
from datetime import datetime, timedelta
from payment_type import PaymentType
from booking import Booking
class AirlineDemo:
    def run(self):
        tejas = Passanger("Tejas", "tejas@gmail.com","P1234")
        print(vars(tejas))
        
        departure_time  = datetime.now() + timedelta(days=1)
        arrival_time = datetime.now() + timedelta(days=2)
        
        newyork_flight = Flight("Newyork", "Delhi", departure_time, arrival_time)
        
        dublin_flight = Flight("Dublin", "Delhi", departure_time, arrival_time)
        print("\n\n *****Flight info *****")
        airline_mgmt = AirlineManagment()
        airline_mgmt.add_flight(newyork_flight)
        airline_mgmt.add_flight(dublin_flight)
        print("\n ***** *****")
        
        available_flight = tejas.search_flight(airline_mgmt, departure_time, arrival_time, "NewYork", "Delhi")
        flight_to_be_booked = available_flight[0]
        
        airline_mgmt.book_flight(tejas, flight_to_be_booked, PaymentType.CREDITCARD, 500)
        print(vars(tejas), tejas.bookings[0].booking_id)

airline_demo = AirlineDemo()
airline_demo.run()