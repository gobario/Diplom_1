from unittest.mock import Mock

from burger import Burger


def test_set_buns_sets_bun():
    burger = Burger()
    bun = Mock()

    burger.set_buns(bun)

    assert burger.bun == bun


def test_add_ingredient_adds_ingredient_to_burger():
    burger = Burger()
    ingredient = Mock()

    burger.add_ingredient(ingredient)

    assert burger.ingredients == [ingredient]


def test_remove_ingredient_removes_ingredient_by_index():
    burger = Burger()
    first_ingredient = Mock()
    second_ingredient = Mock()
    burger.ingredients = [first_ingredient, second_ingredient]

    burger.remove_ingredient(0)

    assert burger.ingredients == [second_ingredient]


def test_move_ingredient_changes_ingredient_position():
    burger = Burger()
    first_ingredient = Mock()
    second_ingredient = Mock()
    third_ingredient = Mock()
    burger.ingredients = [first_ingredient, second_ingredient, third_ingredient]

    burger.move_ingredient(0, 2)

    assert burger.ingredients == [second_ingredient, third_ingredient, first_ingredient]


def test_get_price_returns_sum_of_two_buns_and_ingredients():
    burger = Burger()
    bun = Mock()
    first_ingredient = Mock()
    second_ingredient = Mock()
    bun.get_price.return_value = 100
    first_ingredient.get_price.return_value = 50
    second_ingredient.get_price.return_value = 70
    burger.set_buns(bun)
    burger.ingredients = [first_ingredient, second_ingredient]

    price = burger.get_price()

    assert price == 320
    first_ingredient.get_price.assert_called_once()
    second_ingredient.get_price.assert_called_once()


def test_get_receipt_returns_burger_receipt():
    burger = Burger()
    bun = Mock()
    ingredient = Mock()
    bun.get_name.return_value = 'black bun'
    bun.get_price.return_value = 100
    ingredient.get_type.return_value = 'SAUCE'
    ingredient.get_name.return_value = 'hot sauce'
    ingredient.get_price.return_value = 50
    burger.set_buns(bun)
    burger.add_ingredient(ingredient)

    receipt = burger.get_receipt()

    assert receipt == '(==== black bun ====)\n= sauce hot sauce =\n(==== black bun ====)\n\nPrice: 250'