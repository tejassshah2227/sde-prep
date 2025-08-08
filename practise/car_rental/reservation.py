class Reservation:
    def __init__(self, booked_car, user, payment_info, reservation_type):
        self.booked_car = booked_car
        self.user = user
        self.payment_info = payment_info
        self.id = id(self)
        self.reservation_type = reservation_type
    
    def get_id(self):
        return self.id