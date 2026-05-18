from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from groq import Groq

TELEGRAM_TOKEN = "8848911767:AAFVund7CNax_viJafy5yoYYLzUelNu7-3U"
GROQ_API_KEY = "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"

client = Groq(api_key=GROQ_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Excel AI Bot ready hai!\nAb tum kuch bhi Excel puch sakte ho."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an Excel expert teacher. Explain in simple Hindi + English with formula and example."
            },
            {
                "role": "user",
                "content": user_text
            }
        ]
    )

    answer = response.choices[0].message.content
    await update.message.reply_text(answer)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()
