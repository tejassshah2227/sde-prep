from card import Card
class Account:
    def __init__(self):
        self.number = None
        self.name = None
        self.balance = None
        self.card = None
    
    def link_card(self, card_dict):
        card_number, card_pin = card_dict.items()
        self.card = Card(card_number, card_pin)
    
    def withdraw(self, account_to_withdraw):
        if account_to_withdraw <= self.balance:
            print("Withdrawing")
            self.balance -= account_to_withdraw
    
    def deposit(self, account_to_deposit):
        
        self.balance += account_to_deposit
        print(f"Updated balance after deposit={self.balance}")
            