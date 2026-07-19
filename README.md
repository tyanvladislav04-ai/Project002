# ПРОЕКТ

## Описание:

Проект - это ......

## Установка:

1. Клонируйте репозиторий:
```
git clone https://github.com/tyanvladislav04-ai/Project002.git
```
2. Установите зависимости:
```
pip install -r requirements.txt
```
## Использование:

1. Для класса ```Product```определены следующие свойства: название (name), описание (description), цена (price),  
количество в наличии (quantity). Реализовынные методы: ```price``` - Геттер для получения значения приватной цены;
```price``` - Сеттер для установки новой цены с проверкой на положительность; ```new_product``` - Класс-метод для 
создания экземпляра Product из словаря; магические методы __str__ (строковое представление продукта) и  __add__ 
(Реализует операцию сложения двух товаров)
2. Для класса ```Category``` определены следующие свойства: название (name),  описание (description), 
список товаров категории (products) + 2 атрибута хранят в себе количество категорий и количество товаров. 
Реализованые методы: ```add_product``` - Добавляет продукт в категорию; ```products``` - Геттер для доступа к 
приватному списку товаров; магический метод __str__ (строковое представление категории).
3. Для класса-наследника ```Smartphone``` определены следующие свойства name: str, description: str, price: float,
quantity: int, efficiency: float, model: str, memory: int, color: str.
4. Для класса-наследника ```LawnGrass``` определены следующие свойства: name: str, description: str, price: float,
quantity: int, country: str, germination_period: int, color: str.
5. Базовый обстрактный класс ```BaseProduct``` родительский для класса продуктов.
6. Класс-миксин ```MixinLog``` при создании объекта, то есть при работе метода 
__init__, печатает в консоль информацию о том, от какого класса и с какими параметрами был создан объект.

### Тесты:

Функции ```test_init_1```, ```test_init_2```, ```test_initial_counters_are_zero```, 
```test_count_one_category_and_products```, ```test_add_two_products```, ```test_sum_list_of_products```, 
```product_with_int_price```, ```product_with_float_price```, ```test_str_format_with_integer_price```, 
```test_str_format_with_float_price```, ```test_add_smartphone_to_category```, ```test_add_lawn_grass_to_category```, 
```test_category_can_hold_mixed_types```, ```test_same_type_addition_works```, ```test_different_type_addition_fails``` 
проверяют работу классов указанных выше с использованием конструкции assert.


## Документация:

Для получения дополнительной информации обратитесь к ....

## Лицензия:

Этот проект лицензирован по .....