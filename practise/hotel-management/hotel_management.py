from room import Room
from room_status import RoomStatus
from guest import Guest

class HotelManagement:
    def __init__(self):
        self.rooms = {}
        self.guests = {}
    
    def add_room(self, room_id, room_type, price,):
        room = Room(room_id, room_type, price)
        self.rooms[room.id] = room
        return room.id
    
    def add_guest(self, guest_id, guest_name, email):
        guest = Guest(guest_id, guest_name, email)
        self.guests[guest.id] = guest
        return guest.id
    
    def show_rooms(self):
        for room_id, room in self.rooms.items():
            print(f"{room_id}: {vars(room)}")
    
    def show_guests(self):
        for guest_id, guest in self.guests.items():
            print(f"{guest_id}: {vars(guest)}")
    
    def book_room(self, guest_id, room_type):
        if guest_id in self.guests:
            guest = self.guests[guest_id]
            for room in self.rooms.values():
                if room_type == room.room_type and room.is_avl():
                    print(f"Room {room.id} is available")
                    room.book_room(guest)
                    guest.book_room(room)
                    return True
            print(f"All rooms booked for {room_type}")
            return False
        else:
            print("Guest not registered")
            return False
    
    def checkin(self, guest_id):
        if guest_id in self.guests:
            guest = self.guests[guest_id]
            print(f"{guest.name} wants to checkin")
            if guest.room is not None:
                print(f"{guest.room.status}")
                if guest.room.status == RoomStatus.BOOKED:
                    guest.checkin()
                    return True
                else:
                    print("Something wrong with Booking")
                    return False
            else:
                print(f"No Booking found for {guest.name}")
                return False
        else:
            print("Invalid guest")
            return False
    
    def checkout(self, guest_id):
        if guest_id in self.guests:
            guest = self.guests[guest_id]
            print(f"{guest.name} wants to checkout")
            print(f"")
            if guest.room is not None:
                if guest.room.status == RoomStatus.OCCUPIED:
                    guest.room.checkout()
                    guest.checkout()
                    
                    return True
                else:
                    print(f"Cannot checkout: {guest.room.status}")
                    return False
            else:
                print(f"Room is not assigned to guest : {guest.name}")
                return False
        
      