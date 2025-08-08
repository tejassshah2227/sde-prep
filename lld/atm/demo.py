from account import Account
from card import Card
from atm import ATM

banking = Account() 
account_number1 = banking.create_account("12345", "Tejas Shah", 10000)
account_number2 = banking.create_account("09876", "Sayali Shah", 10000)

card1 = Card(1111, 5949, account_number1)
card2 = Card(2222, 6754, account_number2)

atm = ATM()
atm.add_card(card1)
atm.add_card(card2)

status = atm.authenticate_card(1111, 5949)
if status:
    atm.withdraw(1111, 5000)

