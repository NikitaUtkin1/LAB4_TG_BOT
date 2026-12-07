from telebot import types
from storage import get_user_category, set_user_category


def register_settings_handler(bot):
    @bot.message_handler(func=lambda message: message.text == "⚙️ Настройки")
    def settings_menu(message):
        markup = types.InlineKeyboardMarkup()
        btn_dessert = types.InlineKeyboardButton("🍰 Десерты", callback_data="cat_Dessert")
        btn_chicken = types.InlineKeyboardButton("🍗 Курица", callback_data="cat_Chicken")
        btn_seafood = types.InlineKeyboardButton("🦐 Морепродукты", callback_data="cat_Seafood")
        btn_reset = types.InlineKeyboardButton("❌ Сбросить фильтр", callback_data="cat_")
        markup.add(btn_dessert, btn_chicken, btn_seafood, btn_reset)

        bot.send_message(message.chat.id, "Выбери категорию для поиска:", reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data.startswith('cat_'))
    def callback_inline(call):
        user_id = call.from_user.id
        category = call.data.split('_')[1]

        set_user_category(user_id, category)

        if category:
            bot.answer_callback_query(call.id, f"Категория '{category}' сохранена!")
            bot.edit_message_text(f"Текущая категория: {category}", call.message.chat.id, call.message.message_id)
        else:
            bot.answer_callback_query(call.id, "Фильтр сброшен!")
            bot.edit_message_text("Текущая категория: (все)", call.message.chat.id, call.message.message_id)
