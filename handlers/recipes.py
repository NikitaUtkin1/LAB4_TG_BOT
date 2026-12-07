from telebot import types
from api_client import get_recipe
from exceptions import APIError, RecipeNotFound
from storage import get_user_category
from handlers.start import user_states


def register_recipes_handler(bot):
    # Ловим нажатие на кнопку "Найти рецепт"
    @bot.message_handler(func=lambda message: message.text == "🍲 Найти рецепт")
    def ask_for_dish(message):
        user_states[message.from_user.id] = "waiting_for_dish"
        bot.send_message(message.chat.id, "Напиши название блюда на английском (например, 'Pizza' или 'Sushi'):")

    # Ловим любой текст
    @bot.message_handler(content_types=['text'])
    def text_message(message):
        user_id = message.from_user.id
        state = user_states.get(user_id, "menu")

        # Если бот не ждет названия блюда - просим нажать кнопку
        if state != "waiting_for_dish":
            bot.send_message(message.chat.id,
                             "Пожалуйста, нажми кнопку «🍲 Найти рецепт», чтобы я понял, что ты хочешь кушать.")
            return

        # Если ждем название - ищем рецепт
        category = get_user_category(user_id)
        bot.send_chat_action(message.chat.id, 'typing')

        try:
            text, image_url = get_recipe(message.text, category)
            bot.send_photo(message.chat.id, image_url, caption="Вот что я нашел! 👇")
            bot.send_message(message.chat.id, text, parse_mode='Markdown')
        except RecipeNotFound as e:
            bot.send_message(message.chat.id, f"😔 {e}")
        except APIError as e:
            bot.send_message(message.chat.id, f"⚠️ {e}")
        except Exception as e:
            print(f"Неизвестная ошибка: {e}")
            bot.send_message(message.chat.id, "Произошла непредвиденная ошибка. Попробуйте позже.")

        # После поиска возвращаем в меню
        user_states[user_id] = "waiting_for_dish"