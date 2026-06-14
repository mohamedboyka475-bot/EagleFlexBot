from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Updater, CommandHandler, CallbackContext, CallbackQueryHandler

TOKEN = "8530591010:AAFQjO96UqQC_NMq8S2d-O98wrOxLwaIdDw"

def start(update: Update, context: CallbackContext):
    keyboard = [
        [InlineKeyboardButton("🚀 استخدام البوت", callback_data="use")],
        [InlineKeyboardButton("ℹ️ معلومات عن البوت", callback_data="about")],
        [InlineKeyboardButton("📩 الدعم الفني", url="https://t.me/Mohamed_Zc1911")]
    ]

    update.message.reply_text(
        "👋 أهلاً بك في EagleFlexBot\nاختر من القائمة:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def button_handler(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    if query.data == "about":
        query.message.reply_text(
            "📌 معلومات عن البوت\n\n"
            "🔐 الأمان: بياناتك محفوظة بشكل آمن\n"
            "⚙️ بوت خدمات فليكس"
        )

    elif query.data == "use":
        query.message.reply_text("⏳ سيتم تفعيل الخدمات قريبًا")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button_handler))

    updater.start_polling()
    updater.idle()

if name == "main":
    main()
