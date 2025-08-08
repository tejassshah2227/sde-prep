class MenuItem:
    def __init__(self, name, price, ingredients ):
        self.name = name
        self.price = price
        self.ingredients = ingredients
    
    def get_price(self):
        return self.price
    def get_ingredients(self):
        return self.ingredients