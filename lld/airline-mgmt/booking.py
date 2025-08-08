from enum import Enum
import random
from payment_type import PaymentType

class Bookingstatus(Enum):
    CONFIRMED = "CONFIMED"
    PENDING = "PENDING"
    CANCELLED = "CANCELLED"

class Booking:
    def __init__(self, passanger_name, flight, payment_type, amount):
        
        self.booking_status = Bookingstatus.PENDING
        self.passanger_name = passanger_name
        self.flight = flight
        flight_price = flight.get_price()
        
        if self.check_payment_type(payment_type) and self.check_amount(amount, flight_price):
            self.booking_id = 'PNR' + str(random.randint(100, 200))  # Generate booking_id only if checks pass
            self.booking_status = Bookingstatus.CONFIRMED
        else:
            self.booking_id = None  # No booking ID if conditions aren't met
            self.booking_status = Bookingstatus.CANCELLED

    def check_payment_type(self, payment_type):
        # Check if the payment type is valid
        return payment_type in PaymentType

    def check_amount(self, amount, flight_price):
        # Check if the amount matches the flight price
        return amount == flight_price
       