# Свежие посты источников про ГП (последние N часов) → лог.
import os, asyncio, datetime, re
from telethon import TelegramClient
from telethon.sessions import StringSession
SRC = "harrypotter_hbo garrypotter_hbo i_am_potterhead_hp gaarry_potter Garri_Potter5 hogwartspt harrypotteritsmylif severusneg potter7books frankewinnisays typicalpotterhead hdfilmsnews kino_filmach kinopoisk_soon kinopoisk ne_kinokritik iKinox kinopoisk_Industry stopgameru".split()
HP = re.compile(r"поттер|хогвартс|potter|hogwarts|дамблдор|снейп|роулинг|гермион|волан|эссиеду|литгоу|рэдклиф|уизли|малфой|хагрид", re.I)
H = int(os.environ.get("HOURS", "72"))
async def main():
    since = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=H)
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for u in SRC:
            async for m in c.iter_messages(u, limit=80):
                if m.date < since: break
                t = (m.message or "").strip()
                if not t or not HP.search(t): continue
                med = "фото" if m.photo else ("видео" if m.video else ("док" if m.document else "-"))
                print(f"POST {u}/{m.id} | {m.date:%d.%m %H:%M} | просм {m.views} | {med} | " + t.replace("\n", " ⏎ ")[:700], flush=True)
asyncio.run(main())
