import telebot
import random

bot = telebot.TeleBot("7839140569:AAHVYpeuuk4KcGjn3aeUajy41oO-frMwr6Y")

symbols = "abcdefghijklmnopqrstuvwxyzABCDEFGHTJKLNOPORSTUMDXY21234567890@#*-/*"

# 1 функция  приветсвие
@bot.message_handler()
def handle_message(message):
    text = message.text.lower()

    if text == "привет":
        bot.send_message(message.chat.id, "Привет 🙂")

    elif text.startswith("пароль"):
        make_password(message)

    elif "?" in text:
        yes_no(message)

    else:
        bot.send_message(message.chat.id, "Напиши: привет, пароль 8 или задай вопрос")

# 2 функция  генерация пароля
def make_password(message):
    parts = message.text.split()
    if len(parts) == 2 and parts[1].isdigit():
        n = int(parts[1])
        password = ""

        for i in range(n):
            password += random.choice(symbols)

        bot.send_message(message.chat.id, password)
    else:
        bot.send_message(message.chat.id, "Пример: пароль 8")

# 3 функция  да  нет
def yes_no(message):
    bot.send_message(message.chat.id, random.choice(["Да", "Нет"]))

bot.polling()
