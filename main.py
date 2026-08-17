import telebot
import random

TOKEN = "8659680777:AAFs0QRPuoMqmyk2NXpRfIxPtGRxXzQfi4A"
bot = telebot.TeleBot(TOKEN)

javoblar_bazasi = [
    "Ajoyib fikr, Shoxruz! Buni yana bir marta muhokama qilish kerak.",
    "Tushundim. Bu masala ustida hozircha o'ylayapman.",
    "Qiziq mavzu! Shu yo'nalishda davom etsak yaxshi natija beradi.",
    "To'g'ri topdingiz! Buni qanday amalga oshirishni rejalashtiryapsiz?",
    "Zo'r savol! @BeznesGpt_Bot har doim yordam berishga tayyor.",
    "Ha, bu gapning joni bor. Yana qanday fikrlaringiz bor?"
]

@bot.message_handler(func=lambda message: True)
def chat_with_ai(message):
    user_text = message.text.lower()
    
    if "salom" in user_text:
        ans = "Assalomu alaykum, Shoxruz! Bugun qanday zo'r loyihalar ustida ishlayapmiz?"
    elif "qalaysan" in user_text or "ishlar" in user_text:
        ans = "Rahmat, hammasi zo'r! O'zingiz qalaysiz, ishlaringiz yaxshimi?"
    elif "rahmat" in user_text:
        ans = "Arzimaydi, Shoxruz! Har doim yordam berishga tayyorman."
    elif "dasturlash" in user_text:
        ans = "Dasturlash — bu kelajak! Python va Telegram botlar bo'yicha yana nimalarni o'rganmoqchisiz?"
    elif "?" in user_text:
        ans = f"'{message.text}' degan savolingiz juda qiziq ekan. Buni albatta hal qilamiz!"
    else:
        ans = random.choice(javoblar_bazasi)
        
    bot.reply_to(message, ans)

print("BeznesGpt serverda ishga tushdi...")
bot.infinity_polling()
