
import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from poe_api_wrapper import PoeApi

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
POE_KEY = os.getenv("POE_KEY")
BOT_NAME = "MohaBotDz"

poe = PoeApi(POE_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! انا MohaBotDz، ابعثلي واش تحب و نجاوبك 👌")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text("نخمم... ⏳")
    try:
        for chunk in poe.send_message(BOT_NAME, text):
            pass
        await update.message.reply_text(chunk["text"])
    except Exception as e:
        await update.message.reply_text("صرات مشكلة، عاود ابعثلي")

app = Application.builder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
app.run_polling()

