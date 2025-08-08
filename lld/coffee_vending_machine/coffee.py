class Coffee:
    def __init__(self, name, recipe, price):
        self.name = name
        self.recipe = recipe  # {'water': 200, 'milk': 100, 'coffee': 50}
        self.price = price
    
    def get_price(self):
        return self.price
    
    def get_name(self):
        return self.name
    
    def get_recipe(self):
        return self.recipe
