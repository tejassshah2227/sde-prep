from room_status import RoomStatus
class Room:
    def __init__(self, id, room_type, price):
        self.id = id
        self.room_type = room_type
        self.price = price
        self.guest = None
        self.status = RoomStatus.AVAILABLE
    
    def book_room(self, guest):
        self.guest = guest
        self.status = RoomStatus.BOOKED
    
    def is_avl(self):
        return self.status == RoomStatus.AVAILABLE
    
    def checkout(self):
        self.guest = None
        self.status = RoomStatus.AVAILABLE