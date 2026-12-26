import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler,
    MessageHandler, ContextTypes, filters
)
from openai import OpenAI

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

logging.basicConfig(level=logging.INFO)

menu = ReplyKeyboardMarkup(
    [
        ["🤖 AI bilan suhbat", "📚 Referat tayyorlash"],
        ["📊 Slayd tayyorlash", "🌐 Tarjima"],
        ["🧠 Yordam"]
    ],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men sening shaxsiy AI yordamchingman.\n"
        "Nima kerak bo‘lsa, yozaver!",
        reply_markup=menu
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Men AI suhbat, referat, slayd va tarjima qilishga yordam beraman."
    )

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=text
        )

        answer = response.output_text

        for i in range(0, len(answer), 4000):
            await update.message.reply_text(answer[i:i+4000])

    except Exception as e:
        logging.exception(e)
        await update.message.reply_text(
            "AI bilan bog‘lanishda xatolik. API kalitini tekshir."
        )

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    app.run_polling()

if __name__ == "__main__":
    main()
