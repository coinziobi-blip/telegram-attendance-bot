import logging
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# 🔧 Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# 🗒️ In-memory logs
attendance_log = []
current_signins = set()

# 👋 /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"Hello {user.full_name}! 👋\nWelcome to the new Attendance Bot.\n"
        "Use /signin to sign in, /signout to sign out."
    )

# ✅ /signin
async def signin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    attendance_log.append((user.full_name, 'signin', time))
    current_signins.add(user.full_name)
    await update.message.reply_text(f"✅ {user.full_name} signed in at {time}")

# 👋 /signout
async def signout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    attendance_log.append((user.full_name, 'signout', time))
    current_signins.discard(user.full_name)
    await update.message.reply_text(f"👋 {user.full_name} signed out at {time}")

# 👥 /current
async def current(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not current_signins:
        await update.message.reply_text("No users are currently signed in.")
    else:
        users = "\n".join(current_signins)
        await update.message.reply_text(f"Currently signed in users:\n{users}")

# 📋 /report
async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not attendance_log:
        await update.message.reply_text("📭 No logs yet.")
        return
    text = "\n".join([f"{u} - {a} at {t}" for u, a, t in attendance_log])
    await update.message.reply_text(f"📋 Attendance Report:\n\n{text}")

# 🔐 Your Bot Token here
BOT_TOKEN = "8328736385:AAEVECa9LYP02bpPOXZneGZswQwq6hVinqg"

# 🚀 Launch the bot
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signin", signin))
    app.add_handler(CommandHandler("signout", signout))
    app.add_handler(CommandHandler("current", current))
    app.add_handler(CommandHandler("report", report))

    app.run_polling()

if __name__ == '__main__':
    main()
