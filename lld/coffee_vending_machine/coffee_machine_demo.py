from coffee import Coffee
from coffee_machine import CoffeeMachine
from payment import Payment


if __name__ == "__main__":
    coffeemachine = CoffeeMachine()
    coffeemachine.display_menu()
    
    espresso = coffeemachine.select_item("Expresso")
    if espresso is not None:
        print(f"{espresso.get_name()} selected.. Please pay {espresso.get_price()}")
    
    status = coffeemachine.dispense_coffee(espresso, Payment(3.0))
    if status:
        print(f"Dispensing {espresso.get_name()}")
    
    print("New Order")
    status = coffeemachine.dispense_coffee(espresso, Payment(3.0))
    if status:
        print(f"Dispensing {espresso.get_name()}")