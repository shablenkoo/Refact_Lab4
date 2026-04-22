class Dish:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Dish({self.name}, {self.price})"

class Menu:
    def __init__(self):
        self._dishes = []

    def add_dish(self, dish: Dish):
        self._dishes.append(dish)

    def remove_dish(self, dish_name: str):
        self._dishes = [d for d in self._dishes if d.name != dish_name]

    def get_dishes(self):
        return self._dishes

    def contains_dish(self, dish_name: str):
        return any(d.name == dish_name for d in self._dishes)

class Customer:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email