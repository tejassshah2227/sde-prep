from menu_item import MenuItem
from order_status import Orderstatus
class Order:
    def __init__(self, order_id, customer_name, order_items):
        self.order_id = order_id
        self.customer_name = customer_name
        self.order_items = order_items
        self.total_price = sum(item.price * qty for item, qty in self.order_items.items())
        print(f"Total Order price: {self.total_price}")
        self.order_status = Orderstatus.PENDING
    
    def get_order_id(self):
        return self.order_id
    
    def get_customer_name(self):
        return self.customer_name
    
    def get_total_price(self):
        return self.total_price
    
    def get_order_items(self):
        return self.order_items
    
    def get_order_status(self):
        return self.order_status
    
    def update_order_status(self, status: Orderstatus):
        self.order_status = status
    