from order_status import Orderstatus
class Order:
    def __init__(self, customer_name, order_items, total_price, order_status=Orderstatus.PENDING):
        self.order_id = id(self)
        self.customer_name = customer_name
        self.order_items = order_items
        self.total_price = total_price
        self.order_status = order_status