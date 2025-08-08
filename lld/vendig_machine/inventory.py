from product import Product


class Inventory:
    def __init__(self):
        self.inventory = {}
        
    def add_product(self, product: Product, quantity):
        self.inventory[product.code] = {'product': product, 'quantity':  quantity}
    
    def remove_product(self, product: Product):
        del self.inventory[product.code]
    
    def get_product_quantity(self,product: Product):
        return self.inventory.get(product.code, 0) # return 0 if not in products
    
    def get_product(self, code):
        return self.inventory.get(code, None)
        
    def is_available(self, product):
        return product.code in self.inventory and self.inventory[product.code]["quantity"] > 0
