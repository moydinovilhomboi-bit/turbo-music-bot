import telebot
import yt_dlp
import os

# Sening bot tokening
TOKEN = '8623083095:AAEJLWe4ik6BaiBMlyIyC5EenE_xT-KLDLU'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def fast_download(message):
    q = message.text
    opts = {
        'format': 'bestaudio/audio',
        'outtmpl': 's.m4a',
        'default_search': 'ytsearch1',
        'quiet': True,
        'nocheckcertificate': True,
    }

    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([q if "http" in q else f"ytsearch1:{q}"])
        
        with open('s.m4a', 'rb') as f:
            bot.send_audio(message.chat.id, f)
        
        os.remove('s.m4a')
    except:
        pass

bot.polling(none_stop=True)
