'''
The coffee vending machine should support different types of coffee, such as espresso, cappuccino, and latte.
Each type of coffee should have a specific price and recipe (ingredients and their quantities).
The machine should have a menu to display the available coffee options and their prices.
Users should be able to select a coffee type and make a payment.
The machine should dispense the selected coffee and provide change if necessary.
The machine should track the inventory of ingredients and notify when they are running low.
The machine should handle multiple user requests concurrently and ensure thread safety.
'''

from coffee import Coffee
from ingredient import Ingredient
class CoffeeVendingMachine:
    
    def __init__(self):
        self.menu = []
        self.ingredients = {}
        self.selected_item = None
        
        self.init_menu()
        self.init_ingredients()
    
    def init_ingredients(self):
        self.ingredients["Coffee"] = Ingredient("Coffee", 5)
        self.ingredients["Water"] = Ingredient("Coffee", 5)
        self.ingredients["Sugar"] = Ingredient("Coffee", 5)
        self.ingredients["Coffee"] = Ingredient("Coffee", 5)

    def init_menu(self):
        expresso_menu = {'Water': 2, 'Coffee': 3}
        self.menu.append(Coffee("Expresso", expresso_menu, 2.5))
        
        cappucino_menu = {'Water':2, 'Coffee': 2, 'Sugar': 1}
        self.menu.append(Coffee("Cappucino", cappucino_menu, 3.0))
        
        latte_menu = {'Water':2, 'Coffee': 2, 'Sugar': 2}
        self.menu.append(Coffee("Latte", latte_menu, 3.0))

    def display_menu(self):
        print("\n****Menu****")
        for item in self.menu:
            print(f"{item.get_name()}: {item.get_price()}")
        print("********")

    def select_item(self, coffe_type):
        for item in self.menu:
            if item.get_name().lower() == coffe_type.lower():
                self.selected_item = item
                
                return item
        print("Invalid option selected")
        return None
    
    def dispense_coffee(self, coffee_to_dispense, payment):
        print(f"Coffe_object: {type(coffee_to_dispense)}")
        if coffee_to_dispense.get_price() > payment.amount:
            print("Invalid amount")
            return False
        if self.selected_item.get_name() == coffee_to_dispense.get_name():
            for required_ingredient_name, required_qty in coffee_to_dispense.get_recipe().items():
                if required_ingredient_name in self.ingredients:
                    available_qty = self.ingredients[required_ingredient_name].get_quantity()
                    if required_qty <= available_qty:
                        updated_qty = self.ingredients[required_ingredient_name].get_quantity() - required_qty
                        self.ingredients[required_ingredient_name].update_quantity(updated_qty)
                        print(f"Updated quantity for {required_ingredient_name} = {self.ingredients[required_ingredient_name].get_quantity()}")
                        
                    else:
                        print(f"Not enough {required_ingredient_name}, required quantity={required_qty}, we have {available_qty}")
                        return False
                else:
                    print(f"We dont have {required_ingredient_name} in stock")
                    return False
        return True
            
        
        
