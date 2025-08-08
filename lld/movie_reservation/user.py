import random
class User:
    def __init__(self, name, email):
        self.id = f"user{random.randint(1000, 9999)}"
        self.name = name
        self.email = email
        self.cart = None
        self.order = None
    
    def get_id(self):
        return self.id
    
    def get_name(self):
        return self.name
    
    def get_email(self):
        return self.email