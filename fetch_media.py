# Скачать видео из постов в out/ (артефакт workflow). POSTS="канал/id,канал/id"
import os, asyncio, subprocess
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    c = TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"])
    await c.start(); os.makedirs("out", exist_ok=True)
    for p in os.environ["POSTS"].split(","):
        p, _, cut = p.strip().partition("@")   # канал/id@a-b — оригинальное разрешение, только кусок a..b с
        ch, i = p.split("/")
        m = await c.get_messages(ch, ids=int(i))
        if m and m.media:
            f = await m.download_media(file=f"out/{ch}_{i}")
            print("ok", p, f, flush=True)
            if f and f.endswith(".mp4"):
                import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe()
                if cut:
                    a, b = cut.split("-"); o = f[:-4] + f"_hd_{a}.mp4"
                    subprocess.run([FF, "-v", "error", "-y", "-ss", a, "-to", b, "-i", f, "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", "-b:a", "128k", o])
                    print(subprocess.run([FF, "-i", o], capture_output=True, text=True).stderr[-400:], flush=True)
                else:
                    o = f[:-4] + "_480.mp4"
                    subprocess.run([FF, "-v", "error", "-y", "-i", f, "-vf", "scale=-2:480", "-c:v", "libx264", "-crf", "30", "-preset", "veryfast", "-c:a", "aac", "-b:a", "64k", o])
                os.remove(f); print("сжато", o, os.path.getsize(o), flush=True)
        else: print("нет медиа", p)
    await c.disconnect()
asyncio.run(main())
