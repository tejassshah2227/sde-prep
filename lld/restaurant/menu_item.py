class MenuItem:
    def __init__(self, name, price, ingredients):
        self.name = name
        self.price = price
        self.ingredients = ingredients
    
    def get_name(self):
        return self.name
    
    def get_price(self):
        return self.price
    
    def get_available_quantity(self):
        return self.quantity
    
    def get_ingredients(self):
        return self.ingredients
    
    def update_quantity(self):
        return
    
    def update_inventory(self):
        return