class User:
    def __init__(self, name, email, user_id):

        self.name = name
        self.email = email
        self.user_id = user_id
        self.orders = []
        self.cart = []
    
    def update_cart(self, cart):
        self.cart = cart
    
    def display_cart(self):
        self.cart.display_cart()