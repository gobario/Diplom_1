from database import Database
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


def test_database_returns_available_buns():
    database = Database()
    buns = database.available_buns()

    assert len(buns) == 3
    assert buns[0].get_name() == 'black bun'
    assert buns[0].get_price() == 100
    assert buns[1].get_name() == 'white bun'
    assert buns[1].get_price() == 200
    assert buns[2].get_name() == 'red bun'
    assert buns[2].get_price() == 300


def test_database_returns_available_ingredients():
    database = Database()
    ingredients = database.available_ingredients()

    assert len(ingredients) == 6
    assert ingredients[0].get_type() == INGREDIENT_TYPE_SAUCE
    assert ingredients[0].get_name() == 'hot sauce'
    assert ingredients[0].get_price() == 100
    assert ingredients[3].get_type() == INGREDIENT_TYPE_FILLING
    assert ingredients[3].get_name() == 'cutlet'
    assert ingredients[3].get_price() == 100