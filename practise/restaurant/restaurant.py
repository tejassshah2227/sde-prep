from menu_item import MenuItem
from order import Order
from order_status import Orderstatus
class Restaurant:
    def __init__(self):
        self.orders = []
        self.inventory = {}
        self.menu_items = {}
    
    def add_inventory(self, ingredient, qty):
        self.inventory[ingredient] = self.inventory.get(ingredient, 0) + qty
        print(self.inventory)

    def add_menu_item(self, item_name, price, ingredients):
        menu_item = MenuItem(item_name, price, ingredients)
        self.menu_items[item_name] = menu_item
    
    def show_menu(self):
        for item_name, details in self.menu_items.items():
            print(f"{item_name}: {details.price}")
    
    def place_order(self, cust_name, order_dict):
        print(f"{cust_name} wants to place an order")
        
        total_price = 0
        for order_item, qty in order_dict.items():
            if order_item in self.menu_items:
                total_price += qty * self.menu_items[order_item].get_price()

        print(total_price)
        if self.check_fullfillment(order_dict):
            print("Placing order")
            order = Order(cust_name, order_dict, total_price, Orderstatus.PREPARING)
            self.orders.append(order)
            print([vars(order) for order in self.orders])
        
    def check_fullfillment(self, order):
        print(f"menu_item= {self.menu_items}, order={order}")
        
        for item_name,qty in order.items():
            print(f"item_name={item_name}, qty={qty}, \ninventory:{self.inventory}")
            if item_name in self.menu_items:
                menu_item = self.menu_items[item_name].get_ingredients()
                for req_item, req_qty in menu_item.items():
                    print(f"\treq_item={req_item}, req_qty={req_qty}")
                    if  req_item in self.inventory:
                        if not req_qty * qty <= self.inventory[req_item]:
                            print(f"Order for {item_name}, cannot be fulfilled, {req_qty * qty} required, but only have {self.inventory[req_item]} ")
                            return False
                        else:
                            self.inventory[req_item] -= req_qty * qty
                            print(f"\tUpdated:{self.inventory[req_item]}")
                    else:
                        print(f"\tDonot have {req_item} in inventory")
                        return False
        return True
    def show_current_orders(self):
        pass