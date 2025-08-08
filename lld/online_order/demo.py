from user import User
from online_shopping import OnlineShopping
from product_category import ProductCategory


tejas = User("tejas", "tejas@gmail.com","tejasshah2227")
sayali = User("sayali", "sayali@gmail.com","sayali2227")



online_shop = OnlineShopping()
online_shop.add_user(tejas)
online_shop.add_user(sayali)

apple = online_shop.add_product("Apple Iphone",ProductCategory.ELECTRONICS, 150, 5)
trimmer = online_shop.add_product("Philips Trimmer",ProductCategory.ELECTRONICS, 50, 5)
nike_tracksuit = online_shop.add_product("Nike tracksuit",ProductCategory.FASHION, 50, 5)

online_shop.show_products()

items_to_add_to_cart = {apple: 1, trimmer: 2}
online_shop.add_item_to_cart(tejas, items_to_add_to_cart)

tejas.display_cart()
online_shop.checkout(tejas)

print("After checkout")
online_shop.show_products()