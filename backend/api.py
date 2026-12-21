
from backend.database import initialize_database
from backend.recipes import (
    add_recipe,
    get_all_recipes,
    get_recipe_by_id,
    search_recipes,
    delete_recipe,
    get_categories,
    update_recipe,
    recipe_exists
)
from backend.favorites import (
    add_favorite,
    remove_favorite,
    get_favorites,
    is_favorite
)
from backend.importer import import_recipes


def initialize():
    initialize_database()


def get_recipes():
    return get_all_recipes()


def get_recipe(recipe_id):
    return get_recipe_by_id(recipe_id)


def search(query):
    return search_recipes(query)


def create_recipe(**kwargs):
    return add_recipe(**kwargs)


def edit_recipe(recipe_id, **kwargs):
    return update_recipe(recipe_id, **kwargs)


def remove_recipe(recipe_id):
    return delete_recipe(recipe_id)


def categories():
    return get_categories()


def add_to_favorites(recipe_id):
    return add_favorite(recipe_id)


def remove_from_favorites(recipe_id):
    return remove_favorite(recipe_id)


def favorites():
    return get_favorites()


def check_favorite(recipe_id):
    return is_favorite(recipe_id)


def import_from_json(file_path):
    return import_recipes(file_path)
