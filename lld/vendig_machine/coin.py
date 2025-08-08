class Coin:
    VALID_COINS = [0.10, 0.25, 0.50 ]
   
    @staticmethod
    def is_valid(coin):
        return coin in Coin.VALID_COINS