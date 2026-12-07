import requests
from exceptions import APIError, RecipeNotFound


def get_recipe(dish_name: str, category: str = '') -> tuple:
    """Ищет рецепт по названию и фильтрует по категории."""
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={dish_name}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException:
        raise APIError("Сервис временно недоступен. Попробуйте позже.")

    if not data.get('meals'):
        raise RecipeNotFound(f"Рецепт '{dish_name}' не найден.")

    # Фильтруем результаты по категории на стороне Python
    valid_meals = data['meals']
    if category:
        valid_meals = [m for m in valid_meals if m['strCategory'] == category]

    if not valid_meals:
        raise RecipeNotFound(f"В категории '{category}' рецепта '{dish_name}' нет.")

    meal = valid_meals[0]  # Берем первый подходящий

    # Формируем текст
    text = f"🍽 **{meal['strMeal']}**\n"
    text += f"🌍 Кухня: {meal['strArea']}\n"
    text += f"🏷 Категория: {meal['strCategory']}\n\n"

    text += "🛒 **Ингредиенты:**\n"
    for i in range(1, 21):
        ingredient = meal.get(f'strIngredient{i}')
        measure = meal.get(f'strMeasure{i}')
        if ingredient and ingredient.strip():
            text += f" - {ingredient} ({measure})\n"

    text += f"\n👨‍🍳 **Инструкция:**\n{meal['strInstructions']}\n"

    return text, meal['strMealThumb']
