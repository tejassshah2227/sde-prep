import random
class Show:
    def __init__(self, movie, screening_time):
        self.id = f"show{random.randint(1000, 9999)}"
        self.movie = movie
        self.screening_time = screening_time
        self.total_seats = 10
        self.reserved_seats = set()

    def get_avl_seats(self):
        return set(range(1, self.total_seats + 1)) - self.reserved_seats
    
    def reserve_seats(self, seats_to_book):
        available = self.get_avl_seats()
        if not set(seats_to_book).issubset(available):
            raise Exception("One or more of the requested seats are not available.")
        self.reserved_seats.update(seats_to_book)
    