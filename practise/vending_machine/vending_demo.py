from vending_machine import VendingMachine
class VendingDemo:
    def run(self):
        vending_machine = VendingMachine()
        vending_machine.add_product("P01","Coke", 2.0, 1)
        vending_machine.add_product("P02","Tayto", 3.0, 3)
        vending_machine.add_product("P03","P-Bar", 2.5, 2)
        vending_machine.display_products()
        
        print("\n Selecting product")
        if vending_machine.select_product("P01"):
            print("product found..")
            vending_machine.dispense_product()
        
        print("\n Selecting product")
        if vending_machine.select_product("P04"):
            print("product found.. ")
            vending_machine.dispense_product()
        
        print("\n Selecting product")
        if vending_machine.select_product("P01"):
            print("product found.. ")
            vending_machine.dispense_product()

demo = VendingDemo()

demo.run()