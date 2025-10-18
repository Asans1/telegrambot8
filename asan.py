import telebot
from telebot import types
import time
import random 
import json

TOKEN = "8173838684:AAGL9m7td6tTtkIAziuSooIMrpugbm2HzWg"
bot = telebot.TeleBot(TOKEN)

with open("advices.json", "r", encoding="utf-8") as f:
    data = json.load(f)
    advices = data["advices"]
    quotes = data["quotes"]

def menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Advice of the day", "Quote", "Remind me...", "Add advice", "Exit")
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Hello i am bot helper!" \
    " \n i help people dont forget their deals and helps to be better everyday " \
    "\n open the menu"
    ,reply_markup=menu())

@bot.message_handler(func=lambda m: True)
def handle(message):
    text = message.text.strip()
    if text == "Advice of the day":
        bot.send_message(message.chat.id, random.choice(advices))
    elif text == "Quote":
        bot.send_message(message.chat.id, random.choice(quotes))
    elif text == "Remind me...":
        hide = types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, "What should i remind you? Type it", reply_markup=hide)
        bot.register_next_step_handler(message, get_task)
    elif text =="Ädd advice":
        bot.send_messasge(message.chat.id, "Write me a simple advice and i ll add it ", reply_markup=hide)
        bot.register_next_step_handler(message, add_advice)
    elif text == "Exit":
        bot.send_message(message.chat.id, "GoodBye!")
        reply_markup= types.ReplyKeyboardRemove()
    else:
        bot.send_message(message.chat.id, "Choose something frokm menu")
def get_task(message):
    task = message.text.strip()
    if task.lower() == "забей":
        bot.send_message(message.chat.id, "Napominanie ne sozdano", reply_markup=menu())
        return
    hide = types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, "Через сколько минут напомнить?", reply_markup=hide)
    bot.register_next_step_handler(message, set_timer, task)

def set_timer(message, task):
    try:
        minutes = int(message.text)
        bot.send_message(message.chat.id, f"Ok! I will remind you in {minutes} minutes", reply_markup=menu())
        time.sleep(minutes * 60)
        bot.send_message(message.chat.id, f"Reminder {task}", reply_markup=menu())
    except ValueError:
        bot.send_message(message.chat.id, "Input a number like: 5")

def add_advice(message):
    advice = message.text.strip()
    if advice.lower() == "забей":
        bot.send_message(message.chat.id, "Sovet pustoi",reply_markup=menu())
        return
    with open("advices.json", "r", encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False, indent=2)
        bot.send_message(message.chat.id, "Good advcie i have addded it to colecica", reply_markup=menu())

    

print("Bot started...")
bot.polling(none_stop=True)