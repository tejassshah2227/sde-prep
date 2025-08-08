import random
class Reservation:
    def __init__(self, user, show, seats):
        self.id = f"R{random.randint(1000, 9999)}"
        self.user = user
        self.show = show
        self.seats = seats
    
    def __str__(self):
        return (f"Reservation ID: {self.id}\n"
                f"User: {self.user.name} ({self.user.email})\n"
                f"show: {self.show}\n"
                f"Seats: {self.seats}\n"
                f"Reserved at: {self.show.screening_time.strftime('%Y-%m-%d %H:%M:%S')}")