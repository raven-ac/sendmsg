from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    filters,
    ContextTypes
)

TOKEN = "8554436735:AAFPLPT8FETrG7UnSm7C1brf0L5kPq4ZknY"

channels = [
    "@cryptifynetwork",
    "@myteamisa",
    "@ravenacofficial"
]

ADMIN_ID = 6569900862  # your telegram user id

async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # only admin can use
    if update.effective_user.id != ADMIN_ID:
        return

    for channel in channels:
        try:
            await context.bot.copy_message(
                chat_id=channel,
                from_chat_id=update.effective_chat.id,
                message_id=update.message.message_id
            )
        except Exception as e:
            print(f"Error: {e}")

app = Application.builder().token(TOKEN).build()

# all messages
app.add_handler(
    MessageHandler(filters.ALL, broadcast)
)

print("Bot running...")
app.run_polling()
