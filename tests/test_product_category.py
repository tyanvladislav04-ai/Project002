import pytest
from src.product_category import Product, Category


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
        name="Samsung Galaxy S23 Ultra",
        description="256GB, Серый цвет, 200MP камера",
        price=180000.0,
        quantity=5
    )
    return Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product]
    )

def test_products_format_single_item(category_1, product_1):
    expected = "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт.\n"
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
    expected_output = "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт.\n"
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


