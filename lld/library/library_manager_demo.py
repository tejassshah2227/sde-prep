from book import Book
from member import Member
from library_manager import LibraryManager
class LibraryManagerDemo:
    def run():
        library_manager = LibraryManager()
        print("Adding Members")
        member1 = Member("tejas", 1, "tejas@gmail.com")
        member2 = Member("sayali", 2, "sayali@gmail.com")
        member3 = Member("abc", 3, "abc@gmail.com")
        member4 = Member("abc", 1, "abc@gmail.com")
        
        library_manager.add_member(member1)
        library_manager.add_member(member2)
        library_manager.add_member(member3)
        library_manager.add_member(member4)
        library_manager.display_members()
        
        print("Adding books")
        book1 = Book("B001", "book1", "pub1")
        book2 = Book("B002", "book2", "pub2")
        book3 = Book("B003", "book3", "pub3")
        
        library_manager.add_book(book1)
        library_manager.add_book(book2)
        library_manager.add_book(book3)
        
        print("Removing Members")
        library_manager.remove_member(member3)
        library_manager.display_members()
        
        library_manager.display_books()
        print("Removing Books")
        library_manager.remove_book(book3)
        library_manager.display_books()
        
        print("Member 1 borrowing book")
        library_manager.borrow_book(member1, book1)
        library_manager.borrow_book(member1, book2)
        
        library_manager.display_members()
        print("Member 2 borrowing book")
        library_manager.borrow_book(member2, book1)
        print("Display ..")
        library_manager.display_members()
        
        print("Member 1 returning book")
        library_manager.return_book(member1, book1)
        
        print("Display ..")
        library_manager.display_members()
        
if __name__ == "__main__":
    LibraryManagerDemo.run()
        