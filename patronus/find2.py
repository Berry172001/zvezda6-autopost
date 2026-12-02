# Общие кино/сериал/гик-каналы: сколько постов про ГП за 30 дней.
import os, asyncio, datetime, re
from telethon import TelegramClient, functions, types
from telethon.sessions import StringSession
Q = ["кинопоиск", "новости кино", "новости сериалов", "сериалы новости", "кино новости", "киноновости", "hbo", "гик новости", "фильмы и сериалы", "кинократия", "кинотеатр новости", "фэнтези", "кино и сериалы", "warner bros", "пятый канал кино", "игромания", "stopgame", "кинокритик"]
HP = re.compile(r"поттер|хогвартс|potter|hogwarts|дамблдор|снейп|роулинг|гермион|волан|эссиеду|литгоу|рэдклиф", re.I)
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        found = {}
        for q in Q:
            r = await c(functions.contacts.SearchRequest(q=q, limit=40))
            for ch in r.chats:
                if isinstance(ch, types.Channel) and ch.broadcast and ch.username and (ch.participants_count or 0) >= 0:
                    found[ch.username] = ch
        since = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=30)
        rows = []
        for u, ch in found.items():
            try:
                full = await c(functions.channels.GetFullChannelRequest(u)); subs = full.full_chat.participants_count or 0
                if subs < 20000: continue
                n = hp = 0
                async for m in c.iter_messages(u, limit=400):
                    if m.date < since: break
                    n += 1
                    if m.message and HP.search(m.message): hp += 1
                rows.append((hp, subs, u, ch.title, n))
            except Exception as e: print("ERR", u, repr(e)[:60])
            await asyncio.sleep(0.4)
        rows.sort(reverse=True)
        for r in rows[:60]: print(f"ROW ГП:{r[0]} | {r[1]} | @{r[2]} | {r[3]} | постов:{r[4]}")
asyncio.run(main())
