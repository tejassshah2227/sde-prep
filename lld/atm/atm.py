
class ATM:
    def __init__(self):
        self.cards = {}
    
    def add_card(self, card):
        self.cards[card.card_number] = card
    
    def authenticate_card(self, card_number, pin):
        if card_number in self.cards.keys():
            card = self.cards[card_number]
            if card.authenticate(pin):
                print("Authentication success")
                return True
        print("Invalid PIN")
        return False
    
    def withdraw(self, card_number, amount_to_withdraw):
        card = self.cards[card_number]
        account = card.account
        
        account.withdraw(amount_to_withdraw)
    
    def deposit(self, card_number, amount_to_deposit):
        card = self.cards[card_number]
        account = card.account
        
        account.deposit(amount_to_deposit) 
        