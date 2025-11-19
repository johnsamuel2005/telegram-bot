import telebot

BOT_TOKEN = "8540073830:AAEJSzdfbvxqmHotMtSYORMsMKk9gWrYAgY"
MONETAG_LINK = "https://otieu.com/4/10208003"
FINAL_LINK = "https://mega.nz/folder/OYsiWYSJ#6ZEycshtWVzRR9KC8BPqyQ"
UNLOCK_CODE = "QA3Bq8"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🔥 Welcome to the Unlock Bot!\n\n"
        "To access the protected link, you must complete a quick 10–20 sec ad.\n\n"
        f"👉 Click Ad: {MONETAG_LINK}\n\n"
        "Once done, type **done**."
    )

@bot.message_handler(func=lambda msg: msg.text.lower() == "done")
def verify(message):
    bot.reply_to(
        message,
        "⏳ Verifying your Ad...\n"
        "If completed, enter your unlock code: QA3Bq8"
    )

@bot.message_handler(func=lambda msg: msg.text == UNLOCK_CODE)
def unlocked(message):
    bot.reply_to(
        message,
        f"🎉 Access Granted!\n\nHere is your link:\n👉 {FINAL_LINK}"
    )

@bot.message_handler(func=lambda msg: True)
def wrong(message):
    bot.reply_to(message, "❌ Invalid input.\nType: **done** after finishing the Ad.")

bot.infinity_polling()
