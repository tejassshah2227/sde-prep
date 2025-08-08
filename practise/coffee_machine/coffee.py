class Coffee:
    def __init__(self, name, recipe, price):
        self.name = name
        self.recipe = recipe
        self.price = price
    
    def get_price(self):
        return self.price
    
    def get_recipe(self):
        return self.recipe
    
    def get_name(self):
        return self.name