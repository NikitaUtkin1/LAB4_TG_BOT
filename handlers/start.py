from telebot import types

user_states = {}


def register_start_handler(bot):
    @bot.message_handler(commands=['start'])
    def start_message(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("🍲 Найти рецепт")
        btn2 = types.KeyboardButton("⚙️ Настройки")
        markup.add(btn1, btn2)

        user_states[message.from_user.id] = "menu"

        bot.send_message(
            message.chat.id,
            f"Привет, {message.from_user.first_name}! 👋\n"
            "Я бот-повар. Нажми на кнопку ниже, чтобы начать поиск.",
            reply_markup=markup
        )
