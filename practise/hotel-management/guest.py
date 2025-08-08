from room_status import RoomStatus
class Guest:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email
        self.room = None
    
    def book_room(self, room):
        self.room = room
    
    def get_room_number(self):
        pass
    
    def allocate_room(self):
        pass
    
    def deallocate_room(self):
        pass
    
    def checkin(self):
        self.room.status = RoomStatus.OCCUPIED
    
    def checkout(self):
        self.room = None
    