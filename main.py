import telebot
from config import TOKEN
from handlers.start import register_start_handler
from handlers.settings import register_settings_handler
from handlers.recipes import register_recipes_handler

# Создаем бота
bot = telebot.TeleBot(TOKEN)

# Регистрируем все обработчики
register_start_handler(bot)
register_settings_handler(bot)
register_recipes_handler(bot)

if __name__ == '__main__':
    print("Бот запущен...")
    try:
        bot.infinity_polling()
    except Exception as e:
        print(f"Критическая ошибка: {e}")