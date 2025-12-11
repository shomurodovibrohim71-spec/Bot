from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    JobQueue
)
import pytz
from datetime import timedelta

TOKEN = "8307444620:AAG8pZaMR28vTlArCc3HIUKignWmZZJOQbU"
GROUP_IDS = [-1002276269956]

MESSAGE_TEXT = "Har daqiqadagi avtomatik xabar!"

UZB = pytz.timezone("Asia/Tashkent")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot ishga tushdi!")


async def send_message_every_minute(context: ContextTypes.DEFAULT_TYPE):
    for chat_id in GROUP_IDS:
        try:
            await context.bot.send_message(chat_id, MESSAGE_TEXT)
            print(f"Yuborildi: {chat_id}")
        except Exception as e:
            print(f"Xato: {e}")


def main():
    job_queue = JobQueue()
    app = ApplicationBuilder().token(TOKEN).job_queue(job_queue).build()

    app.add_handler(CommandHandler("start", start))

    # 🔥 HAR Daqiqada xabar yuborish (interval = 60 soniya)
    app.job_queue.run_repeating(
        send_message_every_minute,
        interval=60,        # 60 soniya → 1 daqiqa
        first=10            # bot ishga tushgandan 10s keyin boshlaydi (xohlasangiz 1 deb qo'yishingiz mumkin)
    )

    print("Bot ishlamoqda...")
    app.run_polling()


if __name__ == "__main__":
    main()
