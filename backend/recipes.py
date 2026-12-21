
from backend.database import get_connection


def add_recipe(
    title,
    description,
    instructions,
    prep_time,
    difficulty,
    servings,
    category,
    author="StudentChef",
    ingredients=None
):
    ingredients = ingredients or []

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO recipes (
                title, description, instructions,
                prep_time, difficulty, servings,
                category, author
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            title, description, instructions,
            prep_time, difficulty, servings,
            category, author
        ))

        recipe_id = cursor.lastrowid

        for ingredient in ingredients:
            connection.execute("""
                INSERT INTO ingredients (
                    recipe_id, name, quantity, unit
                )
                VALUES (?, ?, ?, ?)
            """, (
                recipe_id,
                ingredient["name"],
                ingredient.get("quantity"),
                ingredient.get("unit")
            ))

        return recipe_id


def get_all_recipes():
    with get_connection() as connection:
        recipes = connection.execute(
            "SELECT * FROM recipes ORDER BY title"
        ).fetchall()

        return [dict(recipe) for recipe in recipes]


def get_recipe_by_id(recipe_id):
    with get_connection() as connection:
        recipe = connection.execute(
            "SELECT * FROM recipes WHERE id = ?",
            (recipe_id,)
        ).fetchone()

        if recipe is None:
            return None

        result = dict(recipe)

        ingredients = connection.execute("""
            SELECT name, quantity, unit
            FROM ingredients
            WHERE recipe_id = ?
        """, (recipe_id,)).fetchall()

        result["ingredients"] = [
            dict(ingredient) for ingredient in ingredients
        ]

        return result


def search_recipes(query):
    with get_connection() as connection:
        recipes = connection.execute("""
            SELECT * FROM recipes
            WHERE title LIKE ?
               OR description LIKE ?
               OR category LIKE ?
            ORDER BY title
        """, (
            f"%{query}%",
            f"%{query}%",
            f"%{query}%"
        )).fetchall()

        return [dict(recipe) for recipe in recipes]


def delete_recipe(recipe_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM recipes WHERE id = ?",
            (recipe_id,)
        )

        return cursor.rowcount > 0


def get_categories():
    with get_connection() as connection:
        categories = connection.execute("""
            SELECT DISTINCT category
            FROM recipes
            WHERE category IS NOT NULL
            ORDER BY category
        """).fetchall()

        return [row["category"] for row in categories]


def recipe_exists(title):
    with get_connection() as connection:
        result = connection.execute("""
            SELECT 1
            FROM recipes
            WHERE LOWER(TRIM(title)) = LOWER(TRIM(?))
            LIMIT 1
        """, (title,)).fetchone()

        return result is not None


def update_recipe(
    recipe_id,
    title,
    description,
    instructions,
    prep_time,
    difficulty,
    servings,
    category,
    ingredients=None
):
    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE recipes
            SET title = ?,
                description = ?,
                instructions = ?,
                prep_time = ?,
                difficulty = ?,
                servings = ?,
                category = ?
            WHERE id = ?
        """, (
            title,
            description,
            instructions,
            prep_time,
            difficulty,
            servings,
            category,
            recipe_id
        ))

        if cursor.rowcount == 0:
            return False

        if ingredients is not None:
            connection.execute(
                "DELETE FROM ingredients WHERE recipe_id = ?",
                (recipe_id,)
            )

            for ingredient in ingredients:
                connection.execute("""
                    INSERT INTO ingredients (
                        recipe_id, name, quantity, unit
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    recipe_id,
                    ingredient["name"],
                    ingredient.get("quantity"),
                    ingredient.get("unit")
                ))

        return True
