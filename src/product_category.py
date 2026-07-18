class Product:
    """Класс для представления товара"""

    name: str
    description: str
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Метод для инициализации экземпляра класса. Задаем значения атрибутам экземпляра."""
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        """Геттер для получения значения приватной цены"""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Сеттер для установки новой цены с проверкой на положительность"""
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")

    @classmethod
    def new_product(cls, data: dict) -> "Product":
        """Класс-метод для создания экземпляра Product из словаря"""
        return cls(name=data["name"], description=data["description"], price=data["price"], quantity=data["quantity"])

    def __str__(self) -> str:
        """Строковое представление продукта"""
        return f"{self.name}, {self.price:.0f} руб. Остаток: {self.quantity} шт."

    def _cost(self) -> float:
        """Вспомогательный метод для расчета стоимости конкретного товара (цена * кол-во)"""
        return self.price * self.quantity

    def __add__(self, other: "Product") -> float:
        """Реализует операцию сложения двух товаров"""
        if not isinstance(other, Product):
            return NotImplemented
        if type(self) is not type(other):
            raise TypeError(
                f"Нельзя складывать товары разных типов: '{type(self).__name__}' и '{type(other).__name__}'. "
                f"Складывать можно только товары одной категории."
            )

        cost_self = self._cost()
        cost_other = other._cost()

        return cost_self + cost_other


class Smartphone(Product):
    """Класс для представления смартфона (наследник Product)"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ):

        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Класс для представления газонной травы (наследник Product)"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: int,
        color: str,
    ):

        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


class Category:
    """Класс для представления категории товаров."""

    name: str
    description: str
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]):
        """Метод для инициализации экземпляра класса. Задаем значения атрибутам экземпляра."""
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавляет продукт в категорию"""
        if not isinstance(product, Product):
            raise TypeError(
                f"Нельзя добавить объект типа '{type(product).__name__}' в категорию товаров. "
                f"Разрешены только объекты класса Product и его наследники."
            )

        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Геттер для доступа к приватному списку товаров"""
        return "\n".join(str(product) for product in self.__products)

    def __str__(self) -> str:
        """Строковое представление категории"""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."
