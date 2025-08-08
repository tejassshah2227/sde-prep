from typing import Dict, List

from menu_item import MenuItem
from order import Order
from order_status import Orderstatus

class Restaurant:
    def __init__(self):
        self.name = "pizza & burger"
        print("welcome to pizza and burger")
        self.menu_items: Dict[str, MenuItem] = {}
        self.orders: List[Order] = []
        self.inventory = {}
    
    def update_inventory(self, ingredient: str, quantity: int):
        self.inventory[ingredient] = self.inventory.get(ingredient, 0) + quantity
        
    def add_menu_item(self, name, price, ingredients):
        menu_item = MenuItem(name, price,)
        self.menu_items[name] = menu_item
    
    def display_menu(self):
        for item_name, menu_info in self.menu_items.items():
            print(f"{item_name}: {menu_info.get_price()}")

    def place_order(self, customer_name, order_items):
        ordered_items = {}
        
        for item_name, quantity in order_items.items():    
            if item_name in self.menu_items:
               ordered_items[self.menu_items[item_name]] = quantity
               print(f"type: {type(ordered_items)}, ordered_items:{ordered_items}")
            else:
                print(f"{item_name} is not available in requested quantity.")
                return None
    
        order_id = len(self.orders) + 1
        order = Order(order_id, customer_name,ordered_items)
        self.orders.append(order)
        return order
    
    def show_current_inventory(self):
        print(f"Current inventory: {self.inventory}")
    
    def process_order(self, order: Order):
        
        for ordered_item, qty in order.order_items.items():
            for required_ingredient, required_qty in ordered_item.get_ingredients().items():
                if required_ingredient in self.inventory and self.inventory[required_ingredient] >= (required_qty * qty):
                   self.inventory[required_ingredient] -=  (required_qty * qty)
                   order.update_order_status(Orderstatus.PREPARING)
                else:
                    print(f"Not enough {required_ingredient} for {ordered_item.get_name()}")
                    order.update_order_status(Orderstatus.CANNOT_PROCESS)
                    return False
        return True
    
    def process_payment(self, order, payment_type):
        print(f"Received payment of {order.get_total_price()} by {payment_type}")
    
    def show_order_status(self):
        for order in self.orders:
            print(f"{order.get_order_id()}:{order.get_order_status().value}")
    