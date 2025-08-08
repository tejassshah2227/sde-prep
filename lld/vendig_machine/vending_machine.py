from inventory import Inventory
from product import Product
from payment_process import PaymentProcessor

class VendingMachine:
    def __init__(self):
        self.inventory = Inventory()
        self.payment_processor = PaymentProcessor()
        self.selected_product = None
        
    def add_product(self, code, name, price, quantity):
        product = Product(code, name, price)
        self.inventory.add_product(product, quantity)
    
    def select_product(self, code):
        self.selected_product = self.inventory.get_product(code)
        print(self.selected_product, self.selected_product["product"].name)
        if self.selected_product is None:
            raise ValueError(f"{code} is not available")
        
        product = self.selected_product["product"]
        if not self.inventory.is_available(product):
            print("Out of stock")
            return
        print(f"{product.name} is selected")

    def dispense_product(self):
        if not self.selected_product:
            print("No product selected")
            return
            
        product = self.selected_product["product"]
        print(f"{product.price}")
        if not self.payment_processor.deduct(product.price):
            return
            
        self.inventory.inventory[product.code]['quantity'] -= 1
        print(f"Dispensing {product.name}")
            
        change = self.payment_processor.give_change()
        if change:
            print(f"Returning change: {change}")
            
        self.selected_product = None

    
    def display_products(self):
        for code, data in self.inventory.inventory.items():
            product_details = data['product']  # Access the product from the dictionary
            quantity = data['quantity']  # Access the quantity
            print(f"{code}: [Name: {product_details.name}, Price: {product_details.price}, Quantity: {quantity}]")