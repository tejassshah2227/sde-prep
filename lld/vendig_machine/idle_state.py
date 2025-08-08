from vending_macine_state import VendingMachineState
from vending_machine import VendingMachine
from product import Product
from coin import Coin
from note import Note

class IdleState(VendingMachineState):
    
    def select_product(self, product):
        pass
    
    def dispense_product(self):
        pass
    
    def insert_coin(self, coin):
        pass
    
    def insert_note(self, note):
        pass
    
    def return_change(self):
        pass