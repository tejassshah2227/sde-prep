class Product:
   def __init__(self,product_code, name, price, quantity):
         self.product_code = product_code
         self.name = name
         self.price = price
         self.quantity = quantity
   
   def __str__(self):
      return f"Code: {self.product_code}; Name: {self.name}; Price: {self.price}; Qty: {self.quantity}"
   