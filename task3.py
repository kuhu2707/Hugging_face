#Task 3: Build a Telegram bot that replies to a user with AI-generated text.

import telegram.ext 

Token ="8470168679:AAGr-JR47uE85kh8YU7gOc10J-7WQF0hDYg"

updater = telegram.ext.Updater(Token, use_context=True) 

dispatcher = updater.dispatcher 

def start(update, context ):
    update.message.reply_text("Hello , welcome to kuhu's chatboat")
    
    
def help(update , context):
    update.message.reply_text(
    """
    /start -> Welcome to the bot 
    /help -> This particular message 
    /content -> About the content of the bot
    /python -> All about python 
    """
    )
    
def content(update , context):
    update.message.reply_text("This bot is all about python and its libraries")
    
def python(update , context):
    update.message.reply_text("Python is a programming language that lets you work quickly and integrate systems more effectively.")
    
dispatcher.add_handler(telegram.ext.CommandHandler("start", start))
dispatcher.add_handler(telegram.ext.CommandHandler("help", help)) 
dispatcher.add_handler(telegram.ext.CommandHandler("content", content))
dispatcher.add_handler(telegram.ext.CommandHandler("python", python))

updater.start_polling()
updater.idle() 