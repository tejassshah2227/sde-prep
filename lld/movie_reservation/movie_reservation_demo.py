from user import User
from movie_reservation import MovieReservationSystem
from movie import Movie
from show import Show
from datetime import datetime


tejas = User("tejas", "tehjas@gmail.com")
sayali = User("sayali", "abc@gmail.com")


system = MovieReservationSystem()
tejas_id = system.register_users(tejas)
sayali_id = system.register_users(sayali)

inception = Movie("Inception", 120, "A13")
avengers = Movie("Avengers", 150, "A18")

system.add_movies(inception)
system.add_movies(avengers)

screening_time = datetime(2025, 4, 1, 19, 30)
print(screening_time)
inception_show = Show(inception, screening_time)

inception_show_id = system.add_shows(inception_show)



print(f"Availale seats before booking: {system.get_avl_seats(inception_show_id)}")

reservation = system.make_reservation(tejas_id, inception_show_id, screening_time, [1,2,3])
print(f"\n\nReservation details: {reservation}")

print("Available seats after reservation:", system.get_avl_seats(inception_show_id))

system.print_all_details()