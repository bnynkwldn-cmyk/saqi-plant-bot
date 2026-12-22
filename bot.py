import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set")

bot = telebot.TeleBot(TOKEN)

PLANTS = {
    "بوتس": "💧 السقي: كل 5-7 أيام بعد جفاف سطح التربة.\n☀️ الضوء: إضاءة ساطعة غير مباشرة.\n🌱 التربة: خفيفة وجيدة التصريف.",
    "صبار": "💧 السقي: كل 2-3 أسابيع (أو حسب الجفاف الكامل).\n☀️ الضوء: شمس مباشرة أو إضاءة قوية.\n🌱 التربة: رملية خاصة بالصبار والعصاريات.",
    "نعناع": "💧 السقي: منتظم للحفاظ على رطوبة خفيفة دون إغراق.\n☀️ الضوء: شمس جزئية أو إضاءة قوية.\n🌱 التربة: غنية وجيدة التصريف.",
    "الوفيرا": "💧 السقي: كل 10-14 يوماً بعد جفاف التربة.\n☀️ الضوء: ضوء ساطع غير مباشر.\n🌱 التربة: خليط صبار مع بيرلايت للتصريف.",
}


@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    names = "، ".join(PLANTS.keys())
    bot.reply_to(
        message,
        f"أهلاً بك في بوت عناية النباتات (ساقي النباتات) 🌱\nأرسل اسم نبات لمعرفة العناية به: {names}",
    )


@bot.message_handler(func=lambda message: True)
def handle_plant(message):
    text = (message.text or "").strip()
    if text in PLANTS:
        bot.reply_to(message, f"🌿 {text}\n\n{PLANTS[text]}")
    else:
        names = "، ".join(PLANTS.keys())
        bot.reply_to(
            message,
            f"ما عندي معلومات عن «{text}» حالياً. جرّب: {names}",
        )


if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
