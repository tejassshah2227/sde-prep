from book import Book
class Member:
    def __init__(self, name, id, contact):
        self._name = name
        self._id = id
        self._contact = contact
        self._borrowed_books = []

    @property
    def name(self):
        return self._name
    
    @property
    def id(self):
        return self._id
    
    @property
    def contact(self):
        return self._contact
    
    @property
    def borrowed_books(self):
        return self._borrowed_books
    
    def borrow_book(self,book: Book):
        self._borrowed_books.append(book)
    
    def return_book(self,book: Book):
        self._borrowed_books.remove(book)
    
    def __repr__(self):
        # Provide a meaningful representation of the object
        return f"Member(name={self._name}, id={self._id}, contact={self._contact}, borrowed_books={self._borrowed_books})"

    def __str__(self):
        # Provide a user-friendly string representation
        return f"Member [Name: {self._name}, ID: {self._id}, Contact: {self._contact}]"
