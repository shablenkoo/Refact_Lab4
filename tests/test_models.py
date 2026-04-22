import unittest
from src.models import Dish, Menu, Customer

class TestModels(unittest.TestCase):
    def setUp(self):
        self.menu = Menu()
        self.dish = Dish("Pizza", 200)

    def test_dish_creation(self):
        self.assertEqual(self.dish.name, "Pizza")
        self.assertEqual(self.dish.price, 200)

    def test_add_dish_to_menu(self):
        self.menu.add_dish(self.dish)
        self.assertTrue(self.menu.contains_dish("Pizza"))

    def test_remove_dish_from_menu(self):
        self.menu.add_dish(self.dish)
        self.menu.remove_dish("Pizza")
        self.assertFalse(self.menu.contains_dish("Pizza"))

    def test_menu_empty_initially(self):
        self.assertEqual(len(self.menu.get_dishes()), 0)

    def test_customer_data(self):
        c = Customer("Alice", "alice@mail.com")
        self.assertEqual(c.name, "Alice")

    def test_menu_multiple_dishes(self):
        self.menu.add_dish(Dish("A", 10))
        self.menu.add_dish(Dish("B", 20))
        self.assertEqual(len(self.menu.get_dishes()), 2)

    def test_dish_repr(self):
        self.assertEqual(repr(self.dish), "Dish(Pizza, 200)")

    def test_contains_dish_case_sensitive(self):
        self.menu.add_dish(self.dish)
        self.assertFalse(self.menu.contains_dish("pizza"))

    def test_remove_non_existent_dish(self):
        self.menu.add_dish(self.dish)
        self.menu.remove_dish("Sushi")
        self.assertEqual(len(self.menu.get_dishes()), 1)

    def test_customer_email(self):
        c = Customer("Bob", "bob@mail.com")
        self.assertIn("@", c.email)