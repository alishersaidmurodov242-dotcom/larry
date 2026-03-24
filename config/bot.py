import os
import django
from asgiref.sync import sync_to_async
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Django sozlamalarini yuklash
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

# Django modelini olish
from users.models import User

# ORM chaqiruvini async ga o'rash
@sync_to_async
def get_or_create_user(telegram_user_id, first_name):
    user, created = User.objects.get_or_create(
        telegram_id=telegram_user_id,
        defaults={"first_name": first_name}
    )
    return user

@sync_to_async
def get_user_from_db(telegram_user_id):
    return User.objects.get(telegram_id=telegram_user_id)

# Start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("/start bosildi")  # Checklist: bosildi

    telegram_user_id = update.effective_user.id
    first_name = update.effective_user.first_name
    print("User ma’lumoti olindi")  # Checklist: olindi

    # Database ga yozish
    user = await get_or_create_user(telegram_user_id, first_name)
    print("Database ga yozildi")  # Checklist: yozildi

    # Database dan olish
    user_from_db = await get_user_from_db(telegram_user_id)
    print("Database dan olindi")  # Checklist: olindi

    # Userga xabar yuborish
    await update.message.reply_text(f"Salom {user_from_db.first_name}! Bot ishga tushdi!")
    print("Userga yuborildi")  # Checklist: yuborildi

# Botni ishga tushirish
if __name__ == "__main__":
    TOKEN = "8720622555:AAE2I5xNvUJvdlLOM1ipjgs9T5gTRuEGVUs"  # tokenni almashtir
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Bot ishga tushdi...")
    app.run_polling()