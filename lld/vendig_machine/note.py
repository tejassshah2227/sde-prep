class Note:
    VALID_NOTES = [1.0, 5.0 , 10.0, 50.0,100.0]
    
    @staticmethod
    def is_valid(coin):
        return coin in Note.VALID_NOTES