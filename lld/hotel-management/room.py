from room_status import Roomstatus
from room_type import RoomType
class Room:
    def __init__(self, room_number: int, price: float, room_type: RoomType):
        self.room_number = room_number
        self.price = price
        self.status = Roomstatus.AVAILABLE
        self.room_type = room_type
        self.guest_id = None
        
    def get_room_number(self):
        return self.room_number
    
    def get_room_price(self):
        return self.price
    
    def get_room_status(self):
        return self.status

    def get_room_type(self):
        return self.room_type

    def get_guest_id(self):
        return self.guest_id
    
    def book_room(self, guest_id):
        if self.is_available():
            print("here")
            self.status = Roomstatus.BOOKED
            self.guest_id = guest_id
            return True
        else:
            print("Rooms is already booked")
        return False
    
    def check_in(self, guest_id):
        if self.get_room_status() == Roomstatus.BOOKED and self.get_guest_id() == guest_id:
            self.status = Roomstatus.OCCUPIED
            return True
        return False
    
    def check_out(self):
        if self.status == Roomstatus.OCCUPIED:
            self.status = Roomstatus.AVAILABLE
            self.guest_id = None
            return True
        return False
    
    def is_available(self):
        return self.status == Roomstatus.AVAILABLE