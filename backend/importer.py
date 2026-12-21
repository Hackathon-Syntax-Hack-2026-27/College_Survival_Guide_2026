
import json
from pathlib import Path

from backend.recipes import add_recipe, recipe_exists


def import_recipes(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with file_path.open("r", encoding="utf-8") as file:
        recipes = json.load(file)

    if not isinstance(recipes, list):
        raise ValueError("JSON must contain a list of recipes.")

    imported = 0
    skipped = 0

    required_fields = [
        "title",
        "instructions",
        "prep_time",
        "difficulty",
        "servings",
        "category"
    ]

    for recipe in recipes:
        if not isinstance(recipe, dict):
            skipped += 1
            continue

        if not all(
            recipe.get(field) is not None
            for field in required_fields
        ):
            skipped += 1
            continue

        if not isinstance(recipe["title"], str) or not recipe["title"].strip():
            skipped += 1
            continue

        if recipe_exists(recipe["title"]):
            skipped += 1
            continue

        add_recipe(
            title=recipe["title"],
            description=recipe.get("description", ""),
            instructions=recipe["instructions"],
            prep_time=recipe["prep_time"],
            difficulty=recipe["difficulty"],
            servings=recipe["servings"],
            category=recipe["category"],
            author=recipe.get("author", "StudentChef"),
            ingredients=recipe.get("ingredients", [])
        )

        imported += 1

    return {
        "imported": imported,
        "skipped": skipped
    }
