from abc import ABC, abstractmethod
from src.models import Dish, Customer

#SINGLETON PATTERN
class OrderDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(OrderDatabase, cls).__new__(cls)
            cls._instance.orders = []
        return cls._instance

    def save_order(self, order):
        self.orders.append(order)

    def clear(self):
        self.orders = []

#FACTORY PATTERN
class Order(ABC):
    def __init__(self, customer: Customer, dishes: list[Dish]):
        self.customer = customer
        self.dishes = dishes
        self.status = "Created"

class StandardOrder(Order):
    def get_type(self): return "Standard"

class BulkOrder(Order):
    def get_type(self): return "Bulk (Party)"

class OrderFactory:
    @staticmethod
    def create_order(order_type: str, customer: Customer, dishes: list[Dish]):
        if order_type == "standard":
            return StandardOrder(customer, dishes)
        elif order_type == "bulk":
            return BulkOrder(customer, dishes)
        raise ValueError("Unknown order type")

#OBSERVER PATTERN
class Observer(ABC):
    @abstractmethod
    def update(self, order):
        pass

class KitchenNotifier(Observer):
    def __init__(self):
        self.last_received_order = None

    def update(self, order):
        self.last_received_order = order
        print(f"Kitchen notified: Order for {order.customer.name}")

class OrderManager:
    def __init__(self):
        self._observers = []
        self.db = OrderDatabase()

    def attach(self, observer: Observer):
        self._observers.append(observer)

    def place_order(self, order: Order):
        self.db.save_order(order)
        self.notify_observers(order)

    def notify_observers(self, order: Order):
        for observer in self._observers:
            observer.update(order)