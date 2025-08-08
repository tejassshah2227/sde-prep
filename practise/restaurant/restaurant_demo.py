from restaurant import Restaurant

restaurant = Restaurant()

restaurant.add_inventory("Dough", 2)
restaurant.add_inventory("Sauce", 8)
restaurant.add_inventory("Cheese", 5)
restaurant.add_inventory("Chicken", 10)
restaurant.add_inventory("Cheese", 5)
restaurant.add_inventory("Bread", 2)

restaurant.add_menu_item("Pizza", 10, {"Dough":1, "Sauce": 2, "Cheese":1, "Chicken": 2})
restaurant.add_menu_item("Burger", 5, {"Bread":1, "Sauce": 2, "Cheese":1, "Chicken": 2})
restaurant.show_menu()

restaurant.place_order("Alice", {"Pizza": 2, "Burger": 2})