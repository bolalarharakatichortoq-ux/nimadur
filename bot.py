"""
Bolalar Harakati Chortoq — Telegram bot (@ChortoqBT_bot)
Kutubxona: python-telegram-bot 21.6

Vazifasi: quyidagi bo'limlarga javob berish
  📋 Yo'nalishlar        📞 Aloqa
  📝 Ariza qanday topshiriladi   ℹ️ Tashkilot haqida
  🌐 Saytga o'tish        🙋 Savolim bor

Ishga tushirish:
  pip install python-telegram-bot==21.6
  BOT_TOKEN muhit o'zgaruvchisini o'rnating (Railway -> Variables)
  python bot.py
"""

import logging
import os

from telegram import ReplyKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

# ------------------------------------------------------------------
# Tugma matnlari (rasmdagi menyu bilan bir xil bo'lishi kerak)
# ------------------------------------------------------------------
BTN_YONALISH = "📋 Yo'nalishlar"
BTN_ALOQA = "📞 Aloqa"
BTN_ARIZA = "📝 Ariza qanday topshiriladi"
BTN_HAQIDA = "ℹ️ Tashkilot haqida"
BTN_SAYT = "🌐 Saytga o'tish"
BTN_SAVOL = "🙋 Savolim bor"

MAIN_MENU = ReplyKeyboardMarkup(
    [
        [BTN_YONALISH, BTN_ALOQA],
        [BTN_ARIZA, BTN_HAQIDA],
        [BTN_SAYT, BTN_SAVOL],
    ],
    resize_keyboard=True,
)

# ------------------------------------------------------------------
# MATNLAR — bu yerlarni o'zingizning ma'lumotlaringiz bilan
# almashtiring (menga tashlasangiz, shu yerga joylab beraman)
# ------------------------------------------------------------------

TEXT_START = (
    "Assalomu alaykum! 🌿\n\n"
    "<b>Bolalar Harakati — Chortoq tumani</b> rasmiy botiga xush kelibsiz.\n"
    "Quyidagi bo'limlardan birini tanlang 👇"
)

TEXT_YONALISH = (
    "📋 <b>Bolalar harakatining 9 ta yo'nalishi:</b>\n\n"
    "• 👥 Bosh sardor\n"
    "• ⚔️ Jasorat\n"
    "• 🤖 Ustoz AI\n"
    "• 📷 Matbuot va media\n"
    "• 🌱 Yashil makon\n"
    "• 🌍 Ibrat farzandlari\n"
    "• 🎓 Qizlar akademiyasi\n"
    "• 📚 Mutolaa\n"
    "• 🎨 Iqtidor\n\n"
    "Har bir yo'nalish bo'yicha batafsil ma'lumot, amalga oshirilayotgan "
    "loyihalar va ishtirok etish tartibi saytimiz orqali taqdim etiladi."
)

TEXT_ALOQA = (
    "📞 <b>Biz bilan bog'lanish:</b>\n\n"
    "👤 Bosh sardor: Sayyodbek Sanjarbekov\n"
    "📱 +998 94 352 01 23\n"
    "📱 +998 93 262 74 75\n"
    "✉️ bolalarharakati.chortoq@gmail.com\n"
    "📍 Chortoq tumani, Namangan viloyati\n\n"
    "📸 Instagram: @chortoq.yoshlari\n"
    "📢 Telegram kanal: @chortoq_sardorlari"
)

TEXT_ARIZA = (
    "📝 <b>Ariza qanday topshiriladi?</b>\n\n"
    "1️⃣ Saytimizga kiring (pastdagi \"🌐 Saytga o'tish\" tugmasi orqali)\n"
    "2️⃣ \"Ariza topshirish\" bo'limini oching\n"
    "3️⃣ Ism, sinf/maktab va tanlagan yo'nalishingizni kiriting\n"
    "4️⃣ Arizani yuboring — u avtomatik ravishda tuman admin paneliga tushadi\n\n"
    "Savolingiz bo'lsa, \"🙋 Savolim bor\" tugmasini bosing."
)

TEXT_HAQIDA = (
    "ℹ️ <b>Tashkilot haqida</b>\n\n"
    "Bolalar Harakati Chortoq — O'zbekiston Bolalar Tashkilotining "
    "Chortoq tumanidagi rasmiy filiali. Maqsadimiz — tuman yoshlarini "
    "turli yo'nalishlar bo'yicha rivojlantirish, qiziqishlarini aniqlash "
    "va foydali loyihalarga jalb qilish.\n\n"
    "👤 Bosh sardor: Sayyodbek Sanjarbekov"
)

TEXT_SAYT = (
    "🌐 Rasmiy saytimiz:\n"
    "https://chortoqbolalar-tashkiloti.vercel.app/\n\n"
    "(havolani almashtirish kerak bo'lsa — menga real domenni yuboring)"
)

TEXT_SAVOL = (
    "🙋 Savolingizni shu yerga yozib qoldiring — biz tez orada javob beramiz.\n\n"
    "Yoki to'g'ridan-to'g'ri administratorga yozing: @Sayyodbek_Sanjarbekov"
)

TEXT_UNKNOWN = (
    "Kechirasiz, tushunmadim 🙏\n"
    "Iltimos, pastdagi menyudan bo'limni tanlang."
)


# ------------------------------------------------------------------
# HANDLERLAR
# ------------------------------------------------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        TEXT_START, reply_markup=MAIN_MENU, parse_mode=ParseMode.HTML
    )


async def yonalishlar(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(TEXT_YONALISH, parse_mode=ParseMode.HTML)


async def aloqa(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(TEXT_ALOQA, parse_mode=ParseMode.HTML)


async def ariza(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(TEXT_ARIZA, parse_mode=ParseMode.HTML)


async def haqida(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(TEXT_HAQIDA, parse_mode=ParseMode.HTML)


async def saytga_otish(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(TEXT_SAYT, parse_mode=ParseMode.HTML)


async def savolim_bor(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Foydalanuvchini "savol kutish" holatiga o'tkazamiz
    context.user_data["awaiting_question"] = True
    await update.message.reply_text(TEXT_SAVOL, parse_mode=ParseMode.HTML)


async def free_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Menyudagi tugmalarga to'g'ri kelmagan matnlarni qayta ishlaydi."""
    if context.user_data.get("awaiting_question"):
        context.user_data["awaiting_question"] = False
        user = update.effective_user
        # TODO: bu yerga admin guruh/kanal ID sini qo'yib, savolni
        # ADMIN_CHAT_ID ga forward qilish mumkin.
        # admin_chat_id = os.environ.get("ADMIN_CHAT_ID")
        # if admin_chat_id:
        #     await context.bot.send_message(
        #         chat_id=admin_chat_id,
        #         text=f"🙋 Yangi savol\nFoydalanuvchi: {user.full_name} (@{user.username})\n\n{update.message.text}",
        #     )
        await update.message.reply_text(
            "Rahmat! Savolingiz qabul qilindi ✅\nTez orada javob beramiz.",
            reply_markup=MAIN_MENU,
        )
        return

    await update.message.reply_text(TEXT_UNKNOWN, reply_markup=MAIN_MENU)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Xatolik yuz berdi: %s", context.error)


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN topilmadi. Railway'da Variables bo'limiga "
            "BOT_TOKEN qo'shing."
        )

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.Regex(f"^{BTN_YONALISH}$"), yonalishlar))
    application.add_handler(MessageHandler(filters.Regex(f"^{BTN_ALOQA}$"), aloqa))
    application.add_handler(MessageHandler(filters.Regex(f"^{BTN_ARIZA}$"), ariza))
    application.add_handler(MessageHandler(filters.Regex(f"^{BTN_HAQIDA}$"), haqida))
    application.add_handler(MessageHandler(filters.Regex(f"^{BTN_SAYT}$"), saytga_otish))
    application.add_handler(MessageHandler(filters.Regex(f"^{BTN_SAVOL}$"), savolim_bor))

    # Menyudan tashqari yozilgan har qanday matn (savolga javob yoki noma'lum)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, free_text))

    application.add_error_handler(error_handler)

    logger.info("Bot ishga tushdi...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
