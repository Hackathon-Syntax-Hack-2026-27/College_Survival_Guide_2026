
from backend.database import get_connection


def add_favorite(recipe_id):
    with get_connection() as connection:
        try:
            connection.execute(
                "INSERT INTO favorites (recipe_id) VALUES (?)",
                (recipe_id,)
            )
            return True
        except Exception:
            return False


def remove_favorite(recipe_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM favorites WHERE recipe_id = ?",
            (recipe_id,)
        )

        return cursor.rowcount > 0


def get_favorites():
    with get_connection() as connection:
        recipes = connection.execute("""
            SELECT recipes.*
            FROM recipes
            INNER JOIN favorites
            ON recipes.id = favorites.recipe_id
            ORDER BY recipes.title
        """).fetchall()

        return [dict(recipe) for recipe in recipes]


def is_favorite(recipe_id):
    with get_connection() as connection:
        result = connection.execute(
            "SELECT 1 FROM favorites WHERE recipe_id = ?",
            (recipe_id,)
        ).fetchone()

        return result is not None
