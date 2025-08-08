from member import Member
from book import Book
import random

from datetime import datetime

class LibraryManager:
    def __init__(self):
        self.members = []
        self.books = []
        self.max_books_per_user = 2
        self.loan_duration_day = 7
    
    def add_member(self, name, contact):
        member_id = random.randint(100, 999)
        print("Member ID:", member_id)
        member = Member(member_id, name, contact)
        self.members.append(member)
        return member

    def show_members(self):
        print(str(self.members))
    
    def add_book(self, name, publication):
        book_id = random.randint(100, 999)
        print("Book ID:", book_id)
        book = Book(book_id, name, publication)
        self.books.append(book)
        return book
    
    def show_books(self):
        print(str(self.books))
    
    def borrow_book(self, member, book):
        if book.is_avail:
            if len(member.borrowed_books) < self.max_books_per_user:
                book.is_avail = False
                book.borrow_date = datetime.now()
                book.set_member(member)
                member.borrow_book(book)
                
                print(f"{member.name} borrowed {book.name}")
                return True
            else:
                print("return a book before you can borrow another")
                return False
        else:
            print("book is not available at this time")
            return False
    
   
    def return_book(self, member, book):
        if book in member.borrowed_books:
            return_date = datetime.now()
            # if return_date - book.borrow_date.day > 7:
            #     print("late return")
            
            member.return_book(book)
            print("Book returned")
            return True
        else:
            print("Book not borrowed by the user")
            return False