
import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome! Bot successfully online hai 🚀")

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello bhai! 😎")

async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jokes = [
        "Programmer ki chai bhi debugging ke baad banti hai 😂",
        "Computer ko thand lagi, usne Windows band kar di!",
        "Python bola: indentation ka dhyan rakho!"
    ]
    await update.message.reply_text(random.choice(jokes))

async def number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Random number: {random.randint(1, 1000)}"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot ONLINE ✅")

def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN missing!")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("hello", hello))
    app.add_handler(CommandHandler("joke", joke))
    app.add_handler(CommandHandler("number", number))
    app.add_handler(CommandHandler("status", status))

    print("Bot started successfully!")
    app.run_polling()

if __name__ == "__main__":
    main()
