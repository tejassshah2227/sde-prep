from typing import Dict
from threading import Lock

from room import Room
from room_status import Roomstatus
from room_type import RoomType
from guest import Guest

class HotelManagement:
    def __init__(self):
        self.rooms: Dict[str, Room] = {}
        self.guests: Dict[int, Guest] = {}
        self.lock = Lock()
        
    def add_room(self, room_number, price, type):
        room = Room(room_number, price, type)
        self.rooms[room_number] =  room
        
    def add_guest(self, guest_id, guest_name,guest_contact):
        guest = Guest(guest_id, guest_name, guest_contact)
        with self.lock:
            self.guests[guest_id] =  guest
        return guest.get_id()
     
    def book_room(self, guest_id, room_type):
        with self.lock:
            if guest_id not in self.guests:
                print(f"Guest {guest_id} is ot a registered Guest")
                return None
            for room in self.rooms.values():
                if room_type == room.get_room_type():
                    if room.book_room(guest_id):
                        self.guests[guest_id].room_number =  room.get_room_number()
                        print(f"Room {room.get_room_number()} is booked by {guest_id}")
                        return True
            print("Room not available or booked")
            return False
    
    def check_in(self, guest_id):
        print(f"guest {guest_id} wants to check-in")
        if guest_id not in self.guests:
            print("Not registered, cannot check-in")
        
        guest = self.guests[guest_id]
        
        if guest.room_number and self.rooms[guest.room_number].check_in(guest_id):
            print(f"{guest_id} checked in to the room {self.rooms[guest.room_number].room_number}")
            return True
        print("Couldn't check-in")
    
    def check_out(self, guest_id):
        print(f"{guest_id} wants to check-out")
        guest = self.guests[guest_id]
        if guest.get_room_number() is not None and self.rooms[guest.get_room_number()].check_out():
            guest.room_number = None
            print(f"{guest.get_name()} has checked-out of {guest.get_room_number()}") 
        
        return
    
    def show_room_availability(self):
        for room_id, room_info in self.rooms.items():
            print(f"{room_id}: {vars(room_info)}")
    
    def show_guests(self):
        for guest_id, guest_info in self.guests.items():
            print(f"{guest_id}: {vars(guest_info)}")
    