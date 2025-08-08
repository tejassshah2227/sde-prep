from product import Product
from payment_processor import PaymentProcessor
from typing import Dict

class VendingMachine:
    def __init__(self):
        self.products: Dict[int, Product] = {}
        self.payment_processor = PaymentProcessor()
        self.selected_product = None
    
    def add_product(self, product_code, name, price, quantity):
        product = Product(product_code, name, price, quantity)
        self.products[product_code] = {"product": product, "quantity": product.quantity}
    
    def display_products(self):
        for code, product in self.products.items():
            print(f"{code}: {product["product"].name}: {product["quantity"]}")
    
    def select_product(self, product_id_to_dispense):
        for product_id, product_map in self.products.items():
            if product_id ==  product_id_to_dispense:
                print(f"{product_map["product"].name} is selected")
                self.selected_product = product_map["product"]
                print(f"selected_product={self.selected_product}")
                return True
        print("Invalid product_id selected")
        return False
    
    def dispense_product(self):
        selected_prod_id = self.selected_product.product_code
        #print(f"selected_prod_id={selected_prod_id}")
        
        for prod_id, prod_map in self.products.items():
            if prod_id == selected_prod_id:
                if self.products[prod_id]["quantity"] >=1:
                    print("Payment .. ")
                    print(" Dispensing .. ")
                    prod_map["quantity"] -=1
                    return True
                else:
                    print("Product is out of stock")
                    return False
        print("Invalid product_id selected")
        return False
                    
            