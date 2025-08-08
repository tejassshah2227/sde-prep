class Book:
    def __init__(self, book_id, name, publication):
        self.book_id = book_id
        self.name = name
        self.publication = publication
        self.member = None
        self.is_avail= True
        self.borrow_date = None
    
    def __str__(self):
        return f"Book: [Name: {self.name}, ID: {self.book_id}, member: {self.member}]\n"
    
    def __repr__(self):
        # Provide a meaningful representation of the object
        return self.__str__()
    
    def get_member(self):
        return self.member
    
    def set_member(self, member):
        self.member = member
