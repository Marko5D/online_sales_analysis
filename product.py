class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display(self):
        print(f"{self.name} - {self.price}$ ({self.quantity} kom)")

    def update_quantity(self, amount):
        self.quantity += amount