class Member:
    def __init__(self, id, name, contact):
        self.id = id
        self.name = name
        self.contact = contact
        self.borrowed_books = []
    
    def __str__(self):
        return f"Members: [Name: {self.name}, ID: {self.id}, Books: {self.borrowed_books}]\n"
    
    def __repr__(self):
        # Provide a meaningful representation of the object
        return self.__str__()

    def borrow_book(self, book):
        self.borrowed_books.append(book)
    
    def return_book(self, book):
        book.is_avail = True
        self.borrowed_books.remove(book)