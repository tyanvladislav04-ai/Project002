from abc import ABC, abstractmethod


class MixinLog:
    """Миксин для логирования создания объекта через __repr__"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(repr(self))

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}('{self.name}', '{self.description}', '{self.price}', '{self.quantity}')"


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех продуктов."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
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

    def _cost(self) -> float:
        """Вспомогательный метод для расчета стоимости конкретного товара (цена * кол-во)"""
        return self.price * self.quantity

    def __add__(self, other: "Product") -> float:
        """Реализует операцию сложения двух товаров"""
        if not isinstance(other, Product):
            return NotImplemented
        if type(self) != type(other):
            raise TypeError(
                f"Нельзя складывать товары разных типов: '{type(self).__name__}' и '{type(other).__name__}'. "
                f"Складывать можно только товары одной категории."
            )

        cost_self = self._cost()
        cost_other = other._cost()

        return cost_self + cost_other

    @abstractmethod
    def __str__(self) -> str:
        """Каждый конкретный продукт должен иметь свое строковое представление."""
        pass

    @classmethod
    @abstractmethod
    def new_product(cls, data: dict[str, any]) -> "BaseProduct":
        """Метод для создания экземпляра из словаря. Должна быть реализована в наследниках."""
        pass


class Product(MixinLog, BaseProduct):
    """Класс для представления товара"""

    @classmethod
    def new_product(cls, data: dict) -> "Product":
        """Класс-метод для создания экземпляра Product из словаря"""
        return cls(name=data["name"], description=data["description"], price=data["price"], quantity=data["quantity"])

    def __str__(self) -> str:
        """Строковое представление продукта"""
        return f"{self.name}, {self.price:.0f} руб. Остаток: {self.quantity} шт."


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
        germination_period: str,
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

    def middle_price(self) -> float:
        """Подсчитывает среднюю цену всех товаров в категории.
        Если товаров нет, возвращает 0.0, чтобы избежать деления на ноль
        """
        try:
            total_price = sum(product.price for product in self.__products)
            avg = total_price / len(self.__products)
            return avg

        except ZeroDivisionError:
            print("В категории нет товаров, средний ценник равен 0.")
            return 0.0
