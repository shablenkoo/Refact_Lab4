import unittest
from src.models import Customer, Dish
from src.patterns import OrderDatabase, OrderFactory, OrderManager, KitchenNotifier, StandardOrder, BulkOrder


class TestPatterns(unittest.TestCase):
    def setUp(self):
        OrderDatabase().clear()
        self.customer = Customer("Ivan", "ivan@test.com")
        self.dishes = [Dish("Burger", 100)]

    def test_singleton_identity(self):
        db1 = OrderDatabase()
        db2 = OrderDatabase()
        self.assertIs(db1, db2)

    def test_factory_standard_order(self):
        order = OrderFactory.create_order("standard", self.customer, self.dishes)
        self.assertIsInstance(order, StandardOrder)

    def test_factory_bulk_order(self):
        order = OrderFactory.create_order("bulk", self.customer, self.dishes)
        self.assertIsInstance(order, BulkOrder)

    def test_factory_invalid_type(self):
        with self.assertRaises(ValueError):
            OrderFactory.create_order("premium", self.customer, self.dishes)

    def test_observer_notification(self):
        manager = OrderManager()
        kitchen = KitchenNotifier()
        manager.attach(kitchen)

        order = OrderFactory.create_order("standard", self.customer, self.dishes)
        manager.place_order(order)

        self.assertEqual(kitchen.last_received_order, order)

    def test_singleton_storage(self):
        db = OrderDatabase()
        order = OrderFactory.create_order("standard", self.customer, self.dishes)
        db.save_order(order)
        self.assertEqual(len(db.orders), 1)

    def test_order_has_customer(self):
        order = OrderFactory.create_order("standard", self.customer, self.dishes)
        self.assertEqual(order.customer.name, "Ivan")

    def test_bulk_order_type_string(self):
        order = OrderFactory.create_order("bulk", self.customer, self.dishes)
        self.assertEqual(order.get_type(), "Bulk (Party)")

    def test_multiple_observers(self):
        manager = OrderManager()
        k1, k2 = KitchenNotifier(), KitchenNotifier()
        manager.attach(k1)
        manager.attach(k2)
        order = OrderFactory.create_order("standard", self.customer, self.dishes)
        manager.place_order(order)
        self.assertEqual(k1.last_received_order, k2.last_received_order)

    def test_database_clear(self):
        db = OrderDatabase()
        db.save_order("test")
        db.clear()
        self.assertEqual(len(db.orders), 0)