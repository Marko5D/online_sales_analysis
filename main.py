from product import Product
from product_manager import ProductManager
from cart import Cart

pm = ProductManager()

p1 = Product("Laptop", 1000, 2)
p2 = Product("Phone", 500, 3)

pm.add_product(p1)
pm.add_product(p2)

pm.show_products()
print("Ukupna vrednost:", pm.total_value())

cart = Cart()
cart.add_to_cart(p1)
cart.add_to_cart(p2)

cart.show_cart()
print("Za naplatu:", cart.total_price())