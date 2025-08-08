import uuid
from reservation import Reservation

class MovieReservationSystem:
    def __init__(self):
        self.users = {}
        self.movies = {}
        self.shows = {}
        self.reservations = {}
    
    def register_users(self, user):
        self.users[user.id] = user
        return user.id
    
    def add_movies(self, movie):
        self.movies[movie.id] = movie
    
    def add_shows(self, show):
        self.shows[show.id] =  show
        return show.id
    
    def print_all_details(self):
        print("\n\n Users")
        for user_id , user in self.users.items():
            print(f"{user_id}: {vars(user)}")
        
        print("\n\n Movies")
        for movie_id , movie in self.movies.items():
            print(f"{movie_id}: {vars(movie)}")
        
        print("\n\n Shows")
        for show_id , show in self.shows.items():
            print(f"{show_id}: {vars(show)}")
        
        print("\n\n Reservation")
        for reservation_id , reservation in self.reservations.items():
            print(f"{reservation_id}: {vars(reservation)}")
    
    def get_avl_seats(self, show_id):
        if show_id not in self.shows:
            raise Exception("Show not found.")
        else:
            print(f"show_id: {show_id}, {vars(self.shows[show_id])}")
            return self.shows[show_id].get_avl_seats()
    
    #tejas_id, inception_show_id, screening_time, [1,2,3]
    def make_reservation(self, user_id,show_id, screening_time, seats):
        if user_id not in self.users:
            raise Exception("User not found.")
        if show_id not in self.shows:
            raise Exception("Show not found.")
        
        show_to_book = self.shows[show_id]
        print(f"show_to_book: {vars(show_to_book)}")
            
        if screening_time != show_to_book.screening_time:
            raise Exception("Show not found for the time selected.")
        
        show_to_book.reserve_seats(seats)
        
        reservation = Reservation(self.users[user_id], self.shows[show_id], seats)
        self.reservations[reservation.id] = reservation
        
        return reservation
           
        
        
