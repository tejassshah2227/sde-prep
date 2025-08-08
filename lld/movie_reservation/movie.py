import random
class Movie:
    def __init__(self, name, duration, rating):
        self.id = f"movie{random.randint(1000, 9999)}"
        self.name = name
        self.duration = duration
        self.rating = rating
    