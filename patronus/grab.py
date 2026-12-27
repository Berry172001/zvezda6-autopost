# Скачать альбомы/видео источников целиком: POSTS="канал/от-до,канал/номер" -> out/grab
import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    os.makedirs("out/grab", exist_ok=True)
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for s in os.environ["POSTS"].split(","):
            u, r = s.strip().split("/"); a, _, b = r.partition("-"); 
            for m in await c.get_messages(u, ids=list(range(int(a), int(b or a) + 1))):
                if not m: continue
                p = f"out/grab/{u}_{m.id}"
                if m.photo: await c.download_media(m, file=p + ".jpg")
                elif m.video:
                    await c.download_media(m, file=p + ".jpg", thumb=-1)
                    print(m.id, "видео", m.file.duration, m.file.size // 1000000, "МБ")
asyncio.run(main())
