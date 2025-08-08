class Payment:
    def __init__(self, amount, type):
        self.id = id(self)
        self.amount = amount
        self.type = type