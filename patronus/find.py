# Поиск телеграм-каналов про Гарри Поттера: по названию (contacts.Search) и по постам (messages.SearchGlobal).
import os, asyncio, datetime, collections, re
from telethon import TelegramClient, functions, types
from telethon.sessions import StringSession

Q_NAME = ["гарри поттер", "хогвартс", "поттериана", "поттероман", "harry potter", "hogwarts", "wizarding world", "гп сериал", "патронус", "дары смерти"]
Q_POST = ["Гарри Поттер", "Хогвартс", "сериал Гарри Поттер", "HBO Гарри Поттер", "Рэдклифф", "Эмма Уотсон", "Роулинг", "Hogwarts Legacy", "Пэаппа Эссиеду", "Джон Литгоу Дамблдор"]
HP = re.compile(r"поттер|хогвартс|potter|hogwarts|дамблдор|снейп|роулинг|гермион|волан", re.I)

async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        found = {}
        for q in Q_NAME:
            r = await c(functions.contacts.SearchRequest(q=q, limit=50))
            for ch in r.chats:
                if isinstance(ch, types.Channel) and ch.broadcast and ch.username:
                    found[ch.username] = ch
        posts = collections.Counter()
        since = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=30)
        for q in Q_POST:
            r = await c(functions.messages.SearchGlobalRequest(q=q, filter=types.InputMessagesFilterEmpty(), min_date=since, max_date=None,
                        offset_rate=0, offset_peer=types.InputPeerEmpty(), offset_id=0, limit=100, broadcasts_only=True))
            chats = {ch.id: ch for ch in r.chats}
            for m in r.messages:
                ch = chats.get(getattr(m.peer_id, "channel_id", None))
                if ch and ch.username:
                    posts[ch.username] += 1; found.setdefault(ch.username, ch)
        rows = []
        for u, ch in found.items():
            try:
                full = await c(functions.channels.GetFullChannelRequest(u))
                subs = full.full_chat.participants_count or 0
                msgs = await c.get_messages(u, limit=60)
                recent = [m for m in msgs if m.date and m.date > since]
                hp = sum(1 for m in recent if m.message and HP.search(m.message))
                last = msgs[0].date.strftime("%d.%m") if msgs else "-"
                rows.append((subs, u, ch.title, len(recent), hp, posts[u], last))
            except Exception as e:
                print("ERR", u, repr(e)[:80])
            await asyncio.sleep(0.5)
        rows.sort(reverse=True)
        print("ПОДП | @канал | название | постов за 30д (из 60) | про ГП | найдено поиском | последний")
        for r in rows:
            print(f"ROW {r[0]} | @{r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]}")

asyncio.run(main())
