import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

queue = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎮 Request Carry", callback_data="request")],
        [InlineKeyboardButton("📋 Carry Queue", callback_data="queue")],
        [InlineKeyboardButton("👥 Carrier List", callback_data="carrier")],
        [InlineKeyboardButton("📜 Rules", callback_data="rules")],
        [InlineKeyboardButton("📞 Contact Admin", callback_data="contact")]
    ]

    await update.message.reply_text(
        "Welcome to AfterLife Raid Carry Bot!\n\n"
        "Choose an option below:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user = query.from_user

    if query.data == "request":
        if user.id not in queue:
            queue.append(user.id)

        await query.edit_message_text(
            "✅ Your Carry Request has been added to the queue!"
        )

    elif query.data == "queue":
        text = f"📋 Current Queue: {len(queue)} users"

        await query.edit_message_text(text)

    elif query.data == "carrier":
        await query.edit_message_text(
            "👥 Carrier List\n\nNo carriers added yet."
        )

    elif query.data == "rules":
        await query.edit_message_text(
            "📜 Rules\n\n"
            "1. Respect everyone.\n"
            "2. Do not spam requests.\n"
            "3. Follow Admin instructions."
        )

    elif query.data == "contact":
        await query.edit_message_text(
            "📞 Please contact the Bot Admin."
        )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("AfterLifeRaidCarryBot is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
