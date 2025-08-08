class Card:
    def __init__(self, card_number, pin, account):
        self.card_number = card_number
        self.pin = pin
        self.account = account
    
    def authenticate(self, pin_to_auth):
        return pin_to_auth == self.pin
    
    