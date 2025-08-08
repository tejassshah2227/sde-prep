from hotel_management import HotelManagement
from room_type import RoomType
class Demo:
    def run(self):
        hotel = HotelManagement()
        single_room = hotel.add_room("R01", RoomType.SINGLE, 100 )
        double_room = hotel.add_room("R02", RoomType.DOUBLE , 100 )

        tejas = hotel.add_guest("tejasshah2227", "Tejas Shah", 100)
        sayali = hotel.add_guest("sayali2227", "Sayali Shah", 200)

        
        print("\n Book room")
        status = hotel.book_room(tejas, RoomType.SINGLE)
        if status:
            hotel.checkin(tejas)
        
        print("\nShow rooms")
        hotel.show_rooms()
        
        print("\nShow guests")
        hotel.show_guests()
        
        print("\n sayali wants to book")
        status = hotel.book_room(sayali, RoomType.SINGLE)
        print(status)
        
        hotel.checkout(tejas)
        
        print("\n sayali wants to book")
        status = hotel.book_room(sayali, RoomType.SINGLE)
        print(status)
demo = Demo()
demo.run()