import pytest
from src.product_category import Product, Category, Smartphone, LawnGrass, BaseProduct, MixinLog


@pytest.fixture
def product_1():
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)


def test_init_1(product_1):
    assert product_1.name == "Samsung Galaxy S23 Ultra"
    assert product_1.description == "256GB, Серый цвет, 200MP камера"
    assert product_1.price == 180000
    assert product_1.quantity == 5


@pytest.fixture
def category_1():
    product = Product(
        name="Samsung Galaxy S23 Ultra", description="256GB, Серый цвет, 200MP камера", price=180000.0, quantity=5
    )
    return Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product],
    )


def test_products_format_single_item(category_1, product_1):
    expected = "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт."
    assert category_1.products == expected


def test_successive_price_updates(product_1):
    initial_price = product_1.price
    product_1.price = -100
    assert product_1.price == initial_price
    new_valid_price = 1500.75
    product_1.price = new_valid_price
    assert product_1.price == new_valid_price


def test_init_2(category_1):
    assert category_1.name == "Смартфоны"
    assert (
        category_1.description
        == "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни"
    )
    expected_output = "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт."
    assert category_1.products == expected_output


@pytest.fixture(autouse=True)
def reset_counters():
    Category.category_count = 0
    Category.product_count = 0
    yield


def test_initial_counters_are_zero():
    assert Category.category_count == 0
    assert Category.product_count == 0


def test_count_one_category_and_products():
    p1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000, 5)
    p2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)

    cat = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [p1, p2],
    )

    assert Category.category_count == 1
    assert Category.product_count == 2

    assert cat.category_count == 1
    assert cat.product_count == 2


@pytest.fixture
def product_a():
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", price=100, quantity=10)


@pytest.fixture
def product_b():
    return Product("Iphone 15", "512GB, Gray space", price=200, quantity=2)


@pytest.fixture
def product_c():
    return Product("Xiaomi Redmi Note 11", "1024GB, Синий", price=50, quantity=5)


@pytest.fixture
def all_products(product_a, product_b, product_c) -> list[Product]:
    return [product_a, product_b, product_c]


def test_add_two_products(product_a, product_b):
    result = product_a + product_b
    expected = (100 * 10) + (200 * 2)
    assert result == expected
    assert isinstance(result, (int, float))


def test_sum_list_of_products(all_products):
    result = sum(p.price * p.quantity for p in all_products)
    expected = 1650.0
    assert result == expected


@pytest.fixture
def product_with_int_price():
    return Product("Iphone 15", "512GB, Gray space", price=99900, quantity=5)


@pytest.fixture
def product_with_float_price():
    return Product("Xiaomi Redmi Note 11", "1024GB, Синий", price=1499.99, quantity=20)


def test_str_format_with_integer_price(product_with_int_price):
    result = str(product_with_int_price)
    expected = "Iphone 15, 99900 руб. Остаток: 5 шт."

    assert result == expected


def test_str_format_with_float_price(product_with_float_price):
    result = str(product_with_float_price)
    expected = "Xiaomi Redmi Note 11, 1500 руб. Остаток: 20 шт."

    assert result == expected


@pytest.fixture
def empty_category():
    return Category("TestCat", "Description", [])


@pytest.fixture
def base_product():
    return Product("Книга", "Хорошая книга", 500, 10)


@pytest.fixture
def smartphone():
    return Smartphone(
        name="Iphone 15",
        description="512GB, Gray space",
        price=120000,
        quantity=5,
        efficiency=1500000,
        model="15",
        memory=256,
        color="черный",
    )


@pytest.fixture
def lawn_grass():
    return LawnGrass(
        name="Газонная трава",
        description="Элитная трава для газона",
        price=2000,
        quantity=20,
        country="Россия",
        germination_period="7 дней",
        color="ярко-зеленый",
    )


def test_add_smartphone_to_category(empty_category, smartphone):
    empty_category.add_product(smartphone)

    products_str = empty_category.products
    lines = products_str.splitlines()

    assert len(lines) == 1
    assert "Iphone 15" in products_str
    assert "120000" in products_str


def test_add_lawn_grass_to_category(empty_category, lawn_grass):
    empty_category.add_product(lawn_grass)

    products_str = empty_category.products
    lines = products_str.splitlines()

    assert len(lines) == 1
    assert "Газонная трава" in products_str
    assert "2000" in products_str


def test_category_can_hold_mixed_types(empty_category, base_product, smartphone, lawn_grass):
    empty_category.add_product(base_product)
    empty_category.add_product(smartphone)
    empty_category.add_product(lawn_grass)

    lines = empty_category.products.splitlines()
    assert len(lines) == 3

    assert any("Книга" in line for line in lines)
    assert any("Iphone 15" in line for line in lines)
    assert any("Газонная трава" in line for line in lines)


def test_same_type_addition_works(smartphone):
    s2 = Smartphone("Samsung S24", "", 80000, 3, 0.0, "S9", 128, "белый")
    result = smartphone + s2
    expected = (120000 * 5) + (80000 * 3)
    assert result == expected


def test_different_type_addition_fails(smartphone, lawn_grass):
    with pytest.raises(TypeError) as exc_info:
        _ = smartphone + lawn_grass

    msg = str(exc_info.value)
    assert "Нельзя складывать товары разных типов" in msg


@pytest.fixture
def base_product_data():
    return {"name": "Тестовый продукт", "description": "Описание для теста", "price": 100.0, "quantity": 10}


class TestAbstractBaseClass:
    def test_cannot_instantiate_abstract_class(self):
        with pytest.raises(TypeError):
            BaseProduct()

    def test_abstract_methods_implementation(self, base_product_data):
        p = Product(**base_product_data)

        assert isinstance(p.__str__(), str)
        assert "100" in p.__str__()

        new_p = Product.new_product(base_product_data)
        assert isinstance(new_p, Product)
        assert new_p.name == "Тестовый продукт"


def test_product_creation_zero_quantity_raises_value_error():
    with pytest.raises(ValueError, match="Товар с нулевым количеством не может быть добавлен"):
        Product(name="Пустой товар", description="Нет в наличии", price=100.0, quantity=0)


def test_average_price_with_items():
    products = [
        Product(name="Чайник", description="Обычный", price=2000.0, quantity=5),
        Product(name="Кофеварка", description="Хорошая", price=5000.0, quantity=2),
        Product(name="Тостер", description="Простой", price=3000.0, quantity=10),
    ]

    category = Category(name="Техника", description="Бытовая техника", products=products)

    result = category.middle_price()

    assert result


def test_average_price_empty_category():
    empty_products = []
    category = Category(name="Пусто", description="Нет товаров", products=empty_products)

    result = category.middle_price()

    assert result == 0.0
