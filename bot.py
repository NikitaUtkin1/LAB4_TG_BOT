import telebot
from telebot import types
import requests
import json

TOKEN = '9219618740:AAEzuem7DaMsIJ7PcLZ9SS58Fyp5DClwK9Q'
bot = telebot.TeleBot(TOKEN)


# Функция для поиска рецепта через API
def get_recipe(dish_name):
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={dish_name}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Проверка на ошибки сети
        data = response.json()

        if not data['meals']:
            return None  # Ничего не найдено

        meal = data['meals'][0]  # Берем первый рецепт из списка

        # Формируем текст ответа
        text = f"🍽 **{meal['strMeal']}**\n"
        text += f"🌍 Кухня: {meal['strArea']}\n"
        text += f"🏷 Категория: {meal['strCategory']}\n\n"

        text += "🛒 **Ингредиенты:**\n"
        # В API ингредиенты идут отдельными полями (strIngredient1, strIngredient2 и т.д.)
        for i in range(1, 21):
            ingredient = meal.get(f'strIngredient{i}')
            measure = meal.get(f'strMeasure{i}')
            if ingredient and ingredient.strip():
                text += f" - {ingredient} ({measure})\n"

        text += f"\n👨‍🍳 **Инструкция:**\n{meal['strInstructions']}\n"

        # Ссылка на картинку
        image_url = meal['strMealThumb']

        return text, image_url

    except requests.exceptions.RequestException as e:
        print(f"Ошибка API: {e}")
        return None


# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🍲 Найти рецепт")
    btn2 = types.KeyboardButton("⚙️ Настройки")
    markup.add(btn1, btn2)

    bot.send_message(
        message.chat.id,
        f"Привет, {message.from_user.first_name}! 👋\n"
        "Я бот-повар. Напиши мне название блюда на английском (например, 'Pasta' или 'Chicken'), и я найду рецепт!",
        reply_markup=markup
    )


# Обработчик текстовых сообщений
@bot.message_handler(content_types=['text'])
def text_message(message):
    if message.text == "🍲 Найти рецепт":
        bot.send_message(message.chat.id, "Напиши название блюда на английском (например, 'Pizza' или 'Sushi'):")
    elif message.text == "⚙️ Настройки":
        bot.send_message(message.chat.id, "Тут будут настройки (скоро добавим).")
    else:
        # Отправляем сообщение "Печатает..."
        bot.send_chat_action(message.chat.id, 'typing')

        result = get_recipe(message.text)

        if result:
            text, image_url = result

            bot.send_photo(message.chat.id, image_url, caption="Вот что я нашел! 👇")

            bot.send_message(message.chat.id, text, parse_mode='Markdown')
        else:
            bot.send_message(message.chat.id,
                             "😔 Рецепт не найден. Попробуй написать название по-другому (на английском).")


if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()