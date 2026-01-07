import os
import sys

import pytest

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from receipe_system import ReceipeSystem


@pytest.fixture()
def rs():
    return ReceipeSystem()


def test_add_receipe_case_insensitive_uniqueness_and_id_gap(rs):
    first_id = rs.add_receipe("Pasta", ["boil", "mix"], ["noodles", "sauce"])
    assert first_id == "recipe1"
    duplicate = rs.add_receipe("pAsTa", ["boil"], ["noodles"])
    assert duplicate is None
    # next_id increments before duplicate check, so id "recipe2" is skipped
    next_id = rs.add_receipe("Soup", ["boil"], ["water"])
    assert next_id == "recipe3"
    assert rs.hash_map[first_id]["name"] == "Pasta"
    assert rs.hash_map[next_id]["name"] == "Soup"


def test_get_receipe_case_insensitive_and_csv_format(rs):
    rs.add_receipe("Salad", ["chop", "mix"], ["lettuce", "oil"])
    result = rs.get_receipe("sALAd")
    assert result == ["Salad", "lettuce,oil", "chop,mix"]


def test_get_receipe_empty_fields_return_empty_strings(rs):
    rs.hash_map["recipe1"] = {"name": "Toast", "ingredients": [], "steps": []}
    result = rs.get_receipe("toast")
    assert result == ["Toast", "", ""]


def test_get_receipe_returns_empty_list_when_missing(rs):
    assert rs.get_receipe("Missing") == []


def test_update_reciepe_false_when_id_missing(rs):
    updated = rs.update_reciepe("recipe9", "Pie", ["flour"], ["bake"])
    assert updated is False
    assert rs.hash_map == {}


def test_update_reciepe_name_rules_from_current_logic(rs):
    recipe_id = rs.add_receipe("Cake", ["bake"], ["flour"])
    assert recipe_id == "recipe1"
    # Current logic returns False if new name starts or ends with stored name.
    assert rs.update_reciepe(recipe_id, "Cake", ["sugar"], ["mix"]) is True
    assert rs.update_reciepe(recipe_id, "Cake Deluxe", ["sugar"], ["mix"]) is True
    assert rs.update_reciepe(recipe_id, "Deluxe Cake", ["sugar"], ["mix"]) is False
    # Update succeeds only when name neither starts nor ends with stored name.
    assert rs.update_reciepe(recipe_id, "Layered", ["sugar"], ["mix"]) is False
    assert rs.hash_map[recipe_id]["name"] == "Cake Deluxe"
    assert rs.hash_map[recipe_id]["ingredients"] == ["sugar"]
    assert rs.hash_map[recipe_id]["steps"] == ["mix"]


def test_update_then_get_reflects_changes(rs):
    recipe_id = rs.add_receipe("Rice", ["boil"], ["rice"])
    assert rs.update_reciepe(recipe_id, "Grain", ["rice", "water"], ["wash", "boil"]) is False
    assert rs.get_receipe("grain") == []
    assert rs.hash_map[recipe_id]["name"] == "Rice"


def test_delete_then_get_is_empty_and_delete_false_on_repeat(rs):
    recipe_id = rs.add_receipe("Eggs", ["fry"], ["eggs"])
    assert rs.del_receipe(recipe_id) is True
    assert rs.get_receipe("eggs") == []
    assert rs.del_receipe(recipe_id) is False


def test_add_delete_add_sequence_preserves_next_id(rs):
    first_id = rs.add_receipe("Tea", ["steep"], ["water", "tea"])
    assert first_id == "recipe1"
    assert rs.del_receipe(first_id) is True
    second_id = rs.add_receipe("Coffee", ["brew"], ["water", "coffee"])
    assert second_id == "recipe2"

##########################################################
def test_search_receipe_filters_case_insensitive_and_sorts(rs):
    r1 = rs.add_receipe("alpha", ["s"], ["salt", "pepper", "oil"])
    r2 = rs.add_receipe("beta", ["s"], ["salt"])
    r3 = rs.add_receipe("gamma", ["s"], ["salt", "water"])
    r4 = rs.add_receipe("delta", ["s"], ["salt", "water"])
    r5 = rs.add_receipe("epsilon", ["s"], ["salted"])
    result = rs.search_receipe("SALT")
    assert result == [r2, r4, r3, r1]
    assert r5 not in result


def test_search_receipe_returns_empty_when_no_match(rs):
    rs.add_receipe("soup", ["boil"], ["water", "onion"])
    assert rs.search_receipe("salt") == []


def test_list_receipes_order_by_ingredients_len_then_id(rs):
    r1 = rs.add_receipe("one", ["s"], ["a", "b"])
    r2 = rs.add_receipe("two", ["s"], ["a"])
    r3 = rs.add_receipe("three", ["s"], ["c"])
    r4 = rs.add_receipe("four", ["s"], ["a", "c", "d"])
    r5 = rs.add_receipe("five", ["s"], ["x"])
    r6 = rs.add_receipe("six", ["s"], ["x", "y"])
    r7 = rs.add_receipe("seven", ["s"], ["x", "y", "z"])
    r8 = rs.add_receipe("eight", ["s"], ["m"])
    r9 = rs.add_receipe("nine", ["s"], ["m", "n"])
    r10 = rs.add_receipe("ten", ["s"], ["m", "n", "o"])
    r11 = rs.add_receipe("eleven", ["s"], ["p"])
    r12 = rs.add_receipe("twelve", ["s"], ["p", "q"])
    r13 = rs.add_receipe("thirteen", ["s"], ["p", "q", "r"])
    r14 = rs.add_receipe("fourteen", ["s"], ["u"])
    r15 = rs.add_receipe("fifteen", ["s"], ["u", "v"])
    r16 = rs.add_receipe("sixteen", ["s"], ["u", "v", "w"])
    r17 = rs.add_receipe("seventeen", ["s"], ["s"])
    r18 = rs.add_receipe("eighteen", ["s"], ["s", "t"])
    r19 = rs.add_receipe("nineteen", ["s"], ["s", "t", "u"])
    r20 = rs.add_receipe("twenty", ["s"], ["z"])
    result = rs.list_receipes("ingredients")
    assert result == [
        r11,
        r14,
        r17,
        r2,
        r20,
        r3,
        r5,
        r8,
        r1,
        r12,
        r15,
        r18,
        r6,
        r9,
        r10,
        r13,
        r16,
        r19,
        r4,
        r7,
    ]


def test_list_receipes_order_by_name_then_id(rs):
    r1 = rs.add_receipe("Banana", ["s"], ["b"])
    r2 = rs.add_receipe("Apple", ["s"], ["a"])
    r3 = rs.add_receipe("Apricot", ["s"], ["a"])
    result = rs.list_receipes("name")
    assert result == [r2, r3, r1]
