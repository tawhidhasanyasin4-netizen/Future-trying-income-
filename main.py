import telebot
from telebot import types
import sqlite3
import os

TOKEN = os.getenv("8843439904:AAF3beSVDrRgTzoiTZCAyxPFGtrlNwej5hM") 
bot = telebot.TeleBot(8843439904:AAF3beSVDrRgTzoiTZCAyxPFGtrlNwej5hM)

# Database
conn = sqlite3.connect('bot.db', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users
             (user_id INTEGER PRIMARY KEY, balance REAL DEFAULT 0, ref_by INTEGER)''')
conn.commit()

# Keyboard - Future Trying Income
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(
        types.KeyboardButton('💰 ব্যালেন্স'), 
        types.KeyboardButton('📋 কাজ')
    )
    markup.row(
        types.KeyboardButton('💸 উত্তোলন'), 
        types.KeyboardButton('🎧 সাপোর্ট')
    )
    markup.row(
        types.KeyboardButton('👥 আমার রেফারেল'), 
        types.KeyboardButton('🆕 আমি নতুন?')
    )
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    c.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
    if c.fetchone() is None:
        c.execute("INSERT INTO users (user_id) VALUES (?)", (user_id,))
        conn.commit()

    text = f"""🌟 গুরুত্বপূর্ণ নোটিশ

⭐ আজকেও সবাই আনলিমিটেড কাজ করেন
⭐ আর কালকের রিপোর্ট সন্ধ্যার ভিতরে চলে আসবে

✅ আজকে যত কাজ পারেন করতে থাকেন
কেউ মিস দিবেন না নাম্বার বটে কোড মারেন আর
উরাধুরা kop দেন সবাই 🔥"""
    bot.send_message(user_id, text, reply_markup=main_menu())

@bot.message_handler(func=lambda m: True)
def handle(message):
    uid = message.from_user.id
    if message.text == '💰 ব্যালেন্স':
        c.execute("SELECT balance FROM users WHERE user_id=?", (uid,))
        bal = c.fetchone()[0]
        bot.send_message(message.chat.id, f'💰 তোমার ব্যালেন্স: {bal} টাকা')

    elif message.text == '📋 কাজ':
        text = """🌐 Facebook Cookies নতুন মেথড ভিডিও আপলোড ✅

🔔 কিভাবে আনলিমিটেড Facebook Cookies
একাউন্ট করবেন নিচের ভিডিওটি সম্পূর্ণ দেখুন 🔄

🌐 Fb ক্রিয়েট ভিডিও লিংক 📤
https://www.facebook.com/share/18wJQ6u9ri/

🎉 কোড মারলেই ১০০০% কোড রিসিভ হবে পুরাই আগুন 💯

🥇 এই খুশিতে ১০০+ রিয়েক্ট দেও ❤️"""
        bot.send_message(message.chat.id, text)

    elif message.text == '💸 উত্তোলন':
        bot.send_message(message.chat.id, '💸 উত্তোলন: সর্বনিম্ন 50 টাকা\nবিকাশ/নগদ এর জন্য এডমিন: @ttawhid9')

    elif message.text == '👥 আমার রেফারেল':
        link = f'https://t.me/{bot.get_me().username}?start={uid}'
        bot.send_message(message.chat.id, f'👥 তোমার রেফার লিংক:\n{link}\n\nপ্রতি রেফারে 5 টাকা বোনাস')

    elif message.text == '🎧 সাপোর্ট':
        bot.send_message(message.chat.id, '🎧 সাপোর্ট: @ttawhid9\nযেকোনো সমস্যায় মেসেজ দিন')

    elif message.text == '🆕 আমি নতুন?':
        bot.send_message(message.chat.id, '🆕 নিয়ম:\n1. কাজ বাটনে চাপ দাও\n2. কাজ করে স্ক্রিনশট এডমিন কে দাও\n3. ব্যালেন্স জমলে উত্তোলন করো')

bot.polling(none_stop=True)
