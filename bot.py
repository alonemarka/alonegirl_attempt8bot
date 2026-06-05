from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import asyncio

TOKEN = "8955338885:AAE4bkJoyL2z9hd_gk9S_nE7VneEAZ4foA0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔍 Gelişmiş Kullanıcı Bilgi Botu \n\n"
        "Kullanım:\n"
        "• Bir mesaja reply yapıp /bilgi yaz\n"
        "• /bilgi @username yaz"
    )

async def bilgi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
    elif context.args:
        try:
            user = await context.bot.get_chat(context.args[0].replace("@", ""))
        except:
            await update.message.reply_text("❌ Kullanıcı bulunamadı!")
            return
    else:
        user = update.message.from_user

    msg = await update.message.reply_text("🔍 Bilgiler alınıyor...")

    text = f"👤 **Kullanıcı Bilgileri**\n\n"
    text += f"**🆔 ID:** `{user.id}`\n"
    text += f"**👤 Ad:** {user.first_name}\n"
    if user.last_name:
        text += f"**👤 Soyad:** {user.last_name}\n"
    if user.username:
        text += f"**🔖 Username:** @{user.username}\n"
    else:
        text += "**🔖 Username:** Yok\n"
    
    text += f"**⭐ Premium:** {'✅ Evet' if getattr(user, 'is_premium', False) else '❌ Hayır'}\n"
    text += f"**🤖 Bot mu:** {'✅ Evet' if user.is_bot else '❌ Hayır'}\n"
    text += f"**🌐 Dil:** {getattr(user, 'language_code', 'Bilinmiyor')}\n"

    # SangMata Sorgusu
    await msg.edit_text("🔍  eski tag'ler sorgulanıyor...")
    try:
        await context.bot.send_message("girll", f"/info {user.id}")
        await asyncio.sleep(4)
        
        async for message in context.bot.get_chat_history("girll alone", limit=3):
            if message.text and ("Previous" in message.text or "No records" in message.text or "username" in message.text.lower()):
                text += "\n\n📜 **Eski Username'ler:**\n" + message.text
                break
    except:
        text += "\n\n📌 SangMata şu anda yanıt vermedi."

    try:
        photos = await context.bot.get_user_profile_photos(user.id, limit=1)
        if photos.total_count > 0:
            photo = photos.photos[0][-1]
            await msg.delete()
            await update.message.reply_photo(photo.file_id, caption=text, parse_mode='Markdown')
            return
    except:
        pass

    await msg.edit_text(text, parse_mode='Markdown')

# ====================== BOT ======================
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("bilgi", bilgi))

print("✅ Gelişmiş Bilgi Botu + SangMata Çalışıyor...")
app.run_polling()
