from src.models import Dish, Menu, Customer
from src.patterns import OrderFactory, OrderManager, KitchenNotifier

menu = Menu()
pizza = Dish("Піца Маргарита", 180)
menu.add_dish(pizza)

customer = Customer("Олексій", "oleksii@email.com")

manager = OrderManager()
kitchen = KitchenNotifier()
manager.attach(kitchen)

order = OrderFactory.create_order("standard", customer, [pizza])

print("--- Розміщення замовлення ---")
manager.place_order(order)