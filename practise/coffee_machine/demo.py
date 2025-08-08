from coffee_machine import CoffeeVendingMachine
from payment import Payment
coffee_machine = CoffeeVendingMachine()
coffee_machine.display_menu()

expresso = coffee_machine.select_item("Expresso")
if expresso is not None:
    print(f"\n {expresso.get_name()} selected ..Please pay {expresso.get_price()} ")
    status = coffee_machine.dispense_coffee(expresso, Payment(3, "CARD"))
    print(f"{status}")
    
cappucino = coffee_machine.select_item("Cappucino")
if cappucino is not None:
    print(f"\n {cappucino.get_name()} selected ..Please pay {cappucino.get_price()} ")
    status = coffee_machine.dispense_coffee(cappucino, Payment(3, "CARD"))
    print(f"{status}")
    
latte = coffee_machine.select_item("Latte")
if latte is not None:
    print(f"\n {latte.get_name()} selected ..Please pay {latte.get_price()} ")
    status = coffee_machine.dispense_coffee(latte, Payment(3, "CARD"))
    print(f"{status}")