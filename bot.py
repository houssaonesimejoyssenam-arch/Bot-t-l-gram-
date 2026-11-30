from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TOKEN = "9270398967:AAGEFs-hYkDjezu7iCmy8FVLv2YwLX6H-wQ"

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salut ! J'ai bien reçu ton message.")

def main():
    application = ApplicationBuilder().token(TOKEN).build()
    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
    application.add_handler(echo_handler)
    application.run_polling()

if __name__ == '__main__':
    main()
  
