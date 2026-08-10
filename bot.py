import os
import time
import django
import telebot

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from main.models import TelegramMessage

TOKEN = "8768662334:AAGO6153nbqZe7aob11c3LPY-XhaYNac9IY"

bot = telebot.TeleBot(TOKEN)

print("Бот запущен!")

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Привет! Бот работает")


@bot.message_handler(func=lambda message: True)
def save_message(message):
    print("Получено:", message.text)

    try:
        obj = TelegramMessage.objects.create(
            chat_id=message.chat.id,
            username=message.from_user.username or "",
            text=message.text or ""
        )

        print("Сохранено! ID =", obj.id)
        bot.reply_to(message, "Сообщение сохранено")

    except Exception as e:
        print("ОШИБКА:", e)


while True:
    try:
        bot.polling(
            non_stop=True,
            interval=1,
            timeout=10,
            skip_pending=True
        )
    except Exception as e:
        print("Ошибка:", e)
        time.sleep(5)