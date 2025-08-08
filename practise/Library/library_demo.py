from member import Member
from library_mngr import LibraryManager
class LibraryDemo:
    def run(self):
        manager = LibraryManager()
        member1 = manager.add_member("Tejas", "mails4tejas@gmail.com")
        member2 = manager.add_member("Sayali", "mails4saya@gmail.com")
        member3 = manager.add_member("Sau", "mails4sau@gmail.com")
        manager.show_members()
        
        book1 = manager.add_book("Book1", "Publication1")
        book2 = manager.add_book("Book2", "Publication2")
        book3 = manager.add_book("Book3", "Publication3")
        
        manager.show_books()
        
        print("\n Borrow book")
        manager.borrow_book(member1, book1)
        
        print("\n Borrow book")
        manager.borrow_book(member2, book1)
        
        manager.show_members()
        manager.show_books()
        
        print("\n Return book")
        manager.return_book(member1, book1)
        manager.show_members()
        manager.show_books()
        
demo = LibraryDemo()
demo.run()