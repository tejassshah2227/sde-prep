import random
class Flight:
    def __init__(self, src, dest, departure_time, arrival_time):
        self.flight_no = "FR" + str(random.randint(100,999))
        self.src = src
        self.dest = dest
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.available_seats = 1
        self.price = 500
    
    def get_src(self):
        return self.src

    def get_dest(self):
        return self.dest
    
    def get_departure_time(self):
        return self.departure_time
    
    def get_arrival_time(self):
        return self.get_arrival_time
    
    def get_price(self):
        return self.price