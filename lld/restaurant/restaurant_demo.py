from restaurant import Restaurant
from payment_type import Paymentype
from order_status import Orderstatus
class RestaurantDemo:
    @staticmethod
    def run():
        restaurant = Restaurant()
        
        restaurant.update_inventory("Dough", 2)
        restaurant.update_inventory("Sauce", 5)
        restaurant.update_inventory("Cheese", 2)
        restaurant.update_inventory("Chicken", 2)
        restaurant.update_inventory("Bread", 2)
        restaurant.update_inventory("Patty", 2)
        restaurant.update_inventory("Lettuce", 2)
        
        restaurant.add_menu_item("Pizza", 10.0, {'Dough': 1, "Sauce": 2, "Cheese": 1, "Chicken": 1})
        restaurant.add_menu_item("Burger", 7.5, {'Bread': 1, "Sauce": 2, "Cheese": 1, "Patty": 1, "Lettuce": 1})
        
        restaurant.display_menu()
        
        print("\nPlacing Order")
        order1 = restaurant.place_order("Alice", {"Pizza":1, "Burger": 1})
        
        restaurant.show_current_inventory()
        if order1 is not None:
            status = restaurant.process_order(order1)
            if status:
                print("Order can be fulfilled,taking payment")
                restaurant.process_payment(order1, Paymentype.CARD)
                order1.update_order_status(Orderstatus.DELIVERED)
        restaurant.show_current_inventory()
        
        print("\nPlacing Order")
        order2 = restaurant.place_order("Bob", {"Burger": 1})
        if order2 is not None:
            status = restaurant.process_order(order2)
            if status:
                print("Order can be fulfilled,taking payment")
                restaurant.process_payment(order2, Paymentype.CARD)
                order2.update_order_status(Orderstatus.DELIVERED)
        restaurant.show_current_inventory()
        
        restaurant.show_order_status()
if __name__ == "__main__":
    RestaurantDemo.run()