
class Passanger:
    def __init__(self, name, email, passport_no):
        self.name = name
        self.email = email
        self.passport_no = passport_no
        self.bookings = []
        
    def search_flight(self, airline_mgmt, departure_time,arrival_time, source, dest):
        available_flights  = airline_mgmt.search_flight(departure_time, arrival_time, source, dest)
        return available_flights
    