class APIError(Exception):
    """Ошибка при запросе к внешнему API."""
    pass


class RecipeNotFound(Exception):
    """Рецепт не найден."""
    pass
