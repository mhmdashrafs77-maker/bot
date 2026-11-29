import yt_dlp, os
from telegram.ext import Application, CommandHandler, MessageHandler, filters
TOKEN="9259338332:AAGfEtXdy-b1EFqT3l3pOzRVtB3u_Qum4uA"
YDL={'format':'bestaudio/best','outtmpl':'%(id)s.%(ext)s','noplaylist':True,'quiet':True}
async def start(u,c): await u.message.reply_text("شغال 24 ساعة 🔥\nابعت: يوت + اسم الاغنية")
async def song(u,c):
 t=u.message.text
 if not t.lower().startswith("يوت"): return
 s=t[3:].strip()
 m=await u.message.reply_text(f"بدور على {s}...")
 with yt_dlp.YoutubeDL(YDL) as ydl:
  info=ydl.extract_info(f"scsearch1:{s}",download=True)
  if 'entries' in info: info=info['entries'][0]
  p=ydl.prepare_filename(info)
  title=info.get('title',s)
 await u.message.reply_audio(open(p,'rb'),title=title,caption=title)
 await m.delete()
 os.remove(p)
app=Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,song))
app.run_polling()
