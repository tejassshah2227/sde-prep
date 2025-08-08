from coffee import Coffee
from ingredients import Ingredient
from typing import Dict, List
class CoffeeMachine:
    def __init__(self):
        self.ingredients : Dict[str, Ingredient] =  {}
        self.coffee_menu: List[Coffee] = []
        self.initialize_menu()
        self.initialize_ingredients()
        
    def initialize_menu(self):
        expresso_menu = {'Water': 2, 'Coffee': 3}
        self.coffee_menu.append(Coffee("Expresso", expresso_menu, 2.5))
        
        cappucino_menu = {'Water': 2, 'Milk': 2, 'Coffee': 3, 'Sugar': 2}, 
        self.coffee_menu.append(Coffee("Cappucino", cappucino_menu, 2.5))
    
    def initialize_ingredients(self):
        self.ingredients["Coffee"] = Ingredient("Coffee",5)
        self.ingredients["Milk"] = Ingredient("Milk",5)
        self.ingredients["Sugar"] = Ingredient("Sugar",5)
        self.ingredients["Water"] = Ingredient("Water",5)
        for ingredient_name, ingredient_obj  in self.ingredients.items():
            print(f"Ingredient: {ingredient_name}, quantity: {ingredient_obj.get_quantity()}")

    def display_menu(self):
        for coffee in self.coffee_menu:
            print(f"{coffee.get_name()} : {coffee.get_price()}")
    
    def select_item(self, name):
        for item in self.coffee_menu:
            if name.lower() == item.get_name().lower():
                return item
        print("Invalid item selected")
        return None
    
    def dispense_coffee(self, selected_coffee, payment):
        
        if selected_coffee.get_price() > payment.get_payment():
            print("Invalid payment")
            return None

        print(f"Recipe is: {selected_coffee.get_recipe()}")
        for item, required_quantity in selected_coffee.get_recipe().items():
            if not item in self.ingredients or not self.ingredients[item].get_quantity() >= required_quantity:
                print(f"invalid quantit. not enough {item}")
                return False
            else:
                self.ingredients[item].update_quantity(self.ingredients[item].get_quantity() - required_quantity)
                print(f"Updated quantity for {item} is {self.ingredients[item].get_quantity()}")
        return True
        
            
        
        
        