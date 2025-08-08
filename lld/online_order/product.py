class Product:
    def __init__(self, name, category, price, quantity):
        self.id = id(self)
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
    
    def get_price(self):
        return self.price
    
    def get_quantity(self):
        return self.quantity
    
    def update_quantity(self, updated_quantity):
        self.quantity = updated_quantity