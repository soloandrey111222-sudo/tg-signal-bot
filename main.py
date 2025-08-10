import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")  # ID твоего чата в Telegram

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Бот запущен и готов присылать сигналы 📈")

def send_signal(text):
    bot.send_message(CHAT_ID, text)

if __name__ == "__main__":
    bot.polling(none_stop=True)
