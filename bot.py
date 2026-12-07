import telebot
from telebot import types

TOKEN = '9219618740:AAEzuem7DaMsIJ7PcLZ9SS58Fyp5DClwK9Q'
bot = telebot.TeleBot(TOKEN)


# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start_message(message):
    # Создаем кнопки (клавиатуру)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🍲 Найти рецепт")
    btn2 = types.KeyboardButton("⚙️ Настройки")
    markup.add(btn1, btn2)

    bot.send_message(
        message.chat.id,
        f"Привет, {message.from_user.first_name}! 👋\n"
        "Я бот-повар. Помогу найти рецепт любого блюда.\n"
        "Просто напиши название блюда (например, 'Pasta' или 'Chicken'), и я найду рецепт!",
        reply_markup=markup
    )


# Обработчик любых текстовых сообщений (эхо-ответ)
@bot.message_handler(content_types=['text'])
def text_message(message):
    if message.text == "🍲 Найти рецепт":
        bot.send_message(message.chat.id, "Напиши название блюда на английском (например, 'Pizza'):")
    elif message.text == "⚙️ Настройки":
        bot.send_message(message.chat.id, "Тут будут настройки (скоро добавим).")
    else:
        # Пока просто повторяем за пользователем
        bot.send_message(message.chat.id, f"Ты написал: {message.text}. (Скоро я научусь искать рецепты!)")


if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()  # Запускаем бесконечный цикл прослушивания