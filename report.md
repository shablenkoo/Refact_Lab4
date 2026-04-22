## 1. Аналіз відповідності принципам SOLID
В ході проектування системи було дотримано таких принципів:

*   **SRP (Single Responsibility Principle):** Кожен клас має одну зону відповідальності. `Dish` зберігає дані про страву, `Menu` керує переліком страв, а `KitchenNotifier` лише відповідає за сповіщення.
*   **OCP (Open/Closed Principle):** Система відкрита для розширення. Завдяки абстрактному класу `Observer`, ми можемо додати нові типи сповіщень (наприклад, `EmailNotifier` або `SMSNotifier`), не змінюючи код класу `OrderManager`.
*   **DIP (Dependency Inversion Principle):** Клас `OrderManager` (високорівневий модуль) не залежить від `KitchenNotifier` (низькорівневий модуль). Обидва залежать від абстракції `Observer`.

## 2. Реалізовані шаблони проектування

1.  **Singleton (Одинак):** Реалізовано в класі `OrderDatabase`. Гарантує, що всі замовлення зберігаються в єдиному екземплярі бази даних в пам'яті.
2.  **Factory Method (Фабрика):** Клас `OrderFactory` дозволяє створювати різні типи замовлень (`StandardOrder`, `BulkOrder`) на основі строкового параметру, приховуючи логіку інстанціювання.
3.  **Observer (Спостерігач):** Використовується для зв'язку між процесом замовлення та кухнею. `OrderManager` виступає суб'єктом, а `KitchenNotifier` — спостерігачем.

## 3. Результати тестування (TDD)
Відповідно до методології TDD, тести були написані до реалізації основної логіки. Усього реалізовано 20 тестів.

**Журнал запуску тестів:**
```text
test_dish_creation (test_models.TestModels) ... ok
test_add_dish_to_menu (test_models.TestModels) ... ok
... (інші тести) ...
test_singleton_identity (test_patterns.TestPatterns) ... ok
test_factory_standard_order (test_patterns.TestPatterns) ... ok
test_observer_notification (test_patterns.TestPatterns) ... ok

----------------------------------------------------------------------
Ran 20 tests in 0.002s

OK