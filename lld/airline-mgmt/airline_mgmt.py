from flight import Flight
from passanger import Passanger
from booking import Booking, Bookingstatus

class AirlineManagment:
    def __init__(self):
        self.flights = {}
        self.bookings = {}
    
    def add_flight(self, flight):
        if flight is not None and isinstance(flight, Flight):
            self.flights[flight.flight_no] = flight
        print(f"Flights: {', '.join([str(vars(flight)) for flight in self.flights.values()])}")

    def search_flight(self, departure_time, arrival_time, source, dest):
        avl_flights = []
        print(f"AirlineManagment.search_flight: {source}, {dest}")
        for flight in self.flights.values():
            #print(vars(flight))
            print(flight.get_src(), flight.get_dest())
            if (source.strip().lower() == flight.get_src().strip().lower()) and (dest.strip().lower() == flight.get_dest().strip().lower()) and (departure_time <= flight.departure_time) and (arrival_time <= flight.arrival_time):
                
                avl_flights.append(flight)
                print(f"\nFlight is available :{vars(flight)}, {avl_flights}")
        return avl_flights
    
    def book_flight(self, passanger, flight_to_book, payment_type, amount):
        passanger_name = passanger.name
        booking = Booking(passanger_name, flight_to_book, payment_type, amount)
        print(f"\n\nBooking:{vars(booking)}")
        if booking.booking_status ==Bookingstatus.CONFIRMED:
            self.bookings[booking.booking_id] = booking
            passanger.bookings.append(booking)
        print("Here:")
        for booking in self.bookings.values():
            print(vars(booking))
        