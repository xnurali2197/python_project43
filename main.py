class InventorySystem:
    def __init__(self):
        self.inventory = {}

    def add_item(self, item_name, quantity):
        if item_name in self.inventory:
            self.inventory[item_name] += quantity
        else:
            self.inventory[item_name] = quantity

    def remove_item(self, item_name, quantity):
        if item_name in self.inventory:
            if self.inventory[item_name] >= quantity:
                self.inventory[item_name] -= quantity
            else:
                print("Not enough quantity in stock")
        else:
            print("Item not found in inventory")

    def update_item(self, item_name, quantity):
        if item_name in self.inventory:
            self.inventory[item_name] = quantity
        else:
            print("Item not found in inventory")

    def get_item_quantity(self, item_name):
        if item_name in self.inventory:
            return self.inventory[item_name]
        else:
            return 0

    def display_inventory(self):
        for item, quantity in self.inventory.items():
            print(f"Item: {item}, Quantity: {quantity}")


class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item, quantity):
        self.items.append((item, quantity))

    def calculate_total(self):
        total = 0
        for item, quantity in self.items:
            total += item.price * quantity
        return total


class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []

    def place_order(self, order):
        self.orders.append(order)


inventory = InventorySystem()
item1 = Item("Apple", 1.0)
item2 = Item("Banana", 0.5)

inventory.add_item(item1.name, 100)
inventory.add_item(item2.name, 50)

order = Order()
order.add_item(item1, 10)
order.add_item(item2, 20)

customer = Customer("John")
customer.place_order(order)

print("Inventory:")
inventory.display_inventory()
print("Total cost of order:", order.calculate_total())
print("Customer orders:")
for i, order in enumerate(customer.orders):
    print(f"Order {i+1}:")
    for item, quantity in order.items:
        print(f"Item: {item.name}, Quantity: {quantity}, Price: {item.price}")
    print("Total cost of order:", order.calculate_total())