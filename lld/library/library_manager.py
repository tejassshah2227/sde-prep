#https://github.com/ashishps1/awesome-low-level-design/blob/main/solutions/python/librarymanagementsystem/library_manager.py
from book import Book
from member import Member
from datetime import datetime
class LibraryManager:
    def __init__(self):
        self.max_books_per_user = 2
        self.loan_duration_day = 7
        self.members = {}
        self.books = {}
        
    def add_member(self, member: Member):
        if member._id not in self.members:
            
            self.members[member._id] = member
        else:
            print(f"member {member._id} already registered")
    
    def remove_member(self, member: Member):
        if member._id in self.members:
            del self.members[member._id]
            print(f"Member {member._id} deleted")
    
    def add_book(self, book: Book):
        if book._id not in self.books:
            self.books[book._id] = book
        else:
            print(f"member {book._id} already registered")

    def remove_book(self, book: Book):
        if book._id in self.books:
            del self.books[book._id]
            print(f"book {book._id} deleted")
    
    def display_members(self):
        print(str(self.members) + "\n")

    def display_books(self):
        print(str(self.books) + "\n")
        
    def borrow_book(self, member: Member, book: Book):
        #check if member has exceed ed number of books borrow count
        
        if book.is_available:
            if len(member.borrowed_books) < self.max_books_per_user:
                member.borrow_book(book)
                book._is_available = False
                book.borrow_date = datetime.now()
                print(f"{member.name} borrowed {book.title}")
            else:
                print("Borrow limit exceeded.. returnone of the borrowed books first")
        else:
          print(f"book {book.title} is already borrowed ")
    
    def return_book(self, member: Member, book: Book):
        if book in member.borrowed_books:
            return_date = datetime.now
            if (return_date - book.borrow_date).days > self.loan_duration_day:
                print("book is returned late")
            member.return_book(book)
            
