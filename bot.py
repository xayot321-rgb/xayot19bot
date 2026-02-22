import telebot
import requests

TOKEN = "Done! Congratulations on your new bot. You will find it at t.me/xayot19bot. You can now add a description, about section and profile picture for your bot, see /help for a list of commands. By the way, when you've finished creating your cool bot, ping our Bot Support if you want a better username for it. Just make sure the bot is fully operational before you do this.

Use this token to access the HTTP API:
8464937618:AAGOI88NmA4pbPN9ojSSndncBcxMdqMJ-Og
Keep your token secure and store it safely, it can be used by anyone to control your bot.

For a description of the Bot API, see this page: https://core.telegram.org/bots/api

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Menga mavzu yozing, men sizga slayd rejasi tuzib beraman.")

@bot.message_handler(func=lambda message: True)
def generate_slide(message):
    topic = message.text
    response = f"📚 {topic} mavzusi uchun 10 ta slayd rejasi:\n\n"

    for i in range(1, 11):
        response += f"{i}-slayd: {topic} haqida muhim ma'lumotlar\n"

    bot.reply_to(message, response)

bot.polling()
