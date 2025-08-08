class Cart:
    def __init__(self, user, products, total_price ):
        self.user = user
        self.products = products
        self.total_price = total_price
        print(f"{vars(self)}")
    
    def display_cart(self):
        for product in self.products:
            print(f"{product.product_name}, quantity: {product.quantity}")
        print(f"total_price={self.total_price}")