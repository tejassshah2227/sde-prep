from product import Product
from user import User
from cart import Cart
from order_item import OrderItem

class OnlineShopping:
    def __init__(self):
        self.orders = []
        self.products = {}
        self.users = []
    
    def add_user(self, user):
        self.users.append(user)
    
    def add_product(self, name, category, price, quantity):
        product = Product(name, category, price, quantity)
        self.products[product.id] = product
        return product
        
    def show_products(self):
        for product_id,product in self.products.items():
            print(f"{vars(product)}")

    def add_item_to_cart(self, cart_user, products_to_add):
        cart_products = []
        for user in self.users:
            if user.user_id == cart_user.user_id:
                total_price = 0
                for product, qty in products_to_add.items():
                    order_item = OrderItem(product.id, product.name ,qty)
                    cart_products.append(order_item)
                    total_price += product.get_price() * qty
                cart = Cart(user, cart_products, total_price)
                user.update_cart(cart)
                return True
        print(f"{cart_user.user_id} not in system")
        return False
    
    def checkout(self, user):
        cart = user.cart
        if cart is None:
            print("Add items to art before checkout")
            return None
        
        
        print("Checking and managing inventory")
        for cart_product in cart.products:
            reqd_product_id, reqd_quantity = cart_product.product_id, cart_product.quantity
            
            if reqd_product_id in self.products:
                
                product = self.products[reqd_product_id]
                if reqd_quantity >=  product.get_quantity():
                    print(product.get_quantity() - reqd_quantity)
                    self.products[reqd_product_id].update_quantity(product.get_quantity() - reqd_quantity )
        order = Order(user, )