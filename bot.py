from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8573608829:AAFdSicCkN4htp92DajELgywKDVArMPXB6I"
ADMIN_ID = 7990507570 # حط هنا Telegram ID حقك

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    message = f"""
📩 طلب جديد

👤 الاسم: {user.first_name}
🆔 اليوزر: @{user.username}
💬 الرسالة:
{text}
"""

    # يرسل لك الطلب
    await context.bot.send_message(chat_id=ADMIN_ID, text=message)

    # رد تلقائي للمتابع
    await update.message.reply_text("✅ تم استلام طلبك بنجاح وسيتم الرد عليك قريبًا")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()