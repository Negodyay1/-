import telebot
import sqlite3

bot = telebot.TeleBot('no token 0_-?')

@bot.messege_handler(commands=['start'])
def start(messege):
    conn = sqlite3.connect('bd.sql')
    cur = conn.cursor()

    cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary, name varchar(50), pass varchar(50))')
    conn.commt()
    conn.close()
    cur.close()

    bot.send_message(message.chat.id,'таблица создана')
    bot.register_next_step_handler(message, usaer_name)
def user_name(message):
    pass


bot.polling()
