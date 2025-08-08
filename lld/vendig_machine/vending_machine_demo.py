from vending_machine import VendingMachine
from product import Product
from inventory import Inventory

vending_machine = VendingMachine()
vending_machine.add_product("01","Coke", 2.0, 4)
vending_machine.add_product("02","Tayto", 2.5, 2)

vending_machine.display_products()

vending_machine.select_product("01")
# try without balance
vending_machine.dispense_product()

vending_machine.payment_processor.insert_coin(0.5)
vending_machine.payment_processor.insert_coin(0.5)
vending_machine.payment_processor.insert_coin(0.5)
vending_machine.payment_processor.insert_coin(0.5)
vending_machine.payment_processor.insert_coin(0.5)

vending_machine.dispense_product()
vending_machine.display_products()