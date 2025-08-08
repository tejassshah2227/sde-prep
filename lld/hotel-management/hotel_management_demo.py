from hotel_management import HotelManagement
from room_type import RoomType


class HotelManagementDemo:
    def run():
        print("Runing Demo")
        hotel_mgmt = HotelManagement()
        
        hotel_mgmt.add_room("R01", 200, RoomType.DOUBLE)
        hotel_mgmt.add_room("R02", 100, RoomType.SINGLE)
        
        guest1 = hotel_mgmt.add_guest(1,"tejas", "abc@gmail.com")
        guest2 = hotel_mgmt.add_guest(2, "sayali","123@gmail.com")
        guest3 = hotel_mgmt.add_guest(3,"sau", "xyz@gmail.com")
        print(f"{guest1}, {guest2}, {guest3}")
        print("\nShowing rooms")
        hotel_mgmt.show_room_availability()
        
        print("\nShowing guests")
        hotel_mgmt.show_guests()
        
        print("\n Booking room")
        hotel_mgmt.book_room(guest1, RoomType.SINGLE)
        hotel_mgmt.show_room_availability()
        
        #should fail, as the room is already booked
        hotel_mgmt.book_room(guest2, RoomType.SINGLE)
        
        print("\n Checking into room")
        hotel_mgmt.check_in(guest1)
        
        print("\n After check-in")
        hotel_mgmt.show_room_availability()
        hotel_mgmt.show_guests()
        
        print("\n After check-out")
        hotel_mgmt.check_out(guest1)
        
        hotel_mgmt.show_room_availability()
        hotel_mgmt.show_guests()
        
if __name__ == "__main__":
    HotelManagementDemo.run()