import telebot
import threading
import time

TOKEN = "ضع_توكن_البوت_هنا"

bot = telebot.TeleBot(TOKEN)

monitoring = False

@bot.message_handler(commands=['start'])
def start(message):
    global monitoring
    monitoring = True
    bot.reply_to(message, "🟢 بدأ البوت مراقبة المواعيد!")

@bot.message_handler(commands=['stop'])
def stop(message):
    global monitoring
    monitoring = False
    bot.reply_to(message, "🔴 تم إيقاف المراقبة.")

@bot.message_handler(commands=['status'])
def status(message):
    if monitoring:
        bot.reply_to(message, "🟢 البوت يعمل.")
    else:
        bot.reply_to(message, "🔴 البوت متوقف.")

bot.infinity_polling()
