from product import Product
from coin import Coin

class PaymentProcessor:
    def __init__(self):
        self.balance = 0
    
    def insert_coin(self, coin):
        if Coin.is_valid(coin):
            self.balance += coin
            print(f"Inserted {coin}, current balance is {self.balance} cents")
        else:
            print(f"Invalid coin. Enter a coin from {Coin.VALID_COINS}")
    
    def give_change(self):
        
        change = self.balance
        self.balance = 0
        coins = []
        for coin in sorted(Coin.VALID_COINS, reverse=True):
            while change > coin:
                change -=coin
                coins.append(coin)
        return coins
    
    def deduct(self, price):
        if self.balance >= price:
            self.balance -= price
            return True
        else:
            print("Not enough balance. Insert more coins.")
            return False
    