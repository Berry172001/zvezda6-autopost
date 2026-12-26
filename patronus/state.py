# Состояние канала: свои посты (с картинками), отложенные, свежие посты источников с картинками -> out/
import os, asyncio, datetime
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
from dump import SRC, HP
H = 100
async def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    for d in ("own", "sched", "src"): os.makedirs("out/" + d, exist_ok=True)
    log = open("out/state.txt", "w", encoding="utf-8")
    def w(*a): print(*a, file=log, flush=True)
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        async def media(m, p):
            try:
                if m.photo: await c.download_media(m, file=p + ".jpg")
                elif m.video: await c.download_media(m, file=p + ".jpg", thumb=-1)
            except Exception as e: w("  media err", repr(e))
        def head(m): return f"{m.date:%d.%m %H:%M}Z ed={m.edit_date and m.edit_date.strftime('%d.%m %H:%M')} v={m.views} g={m.grouped_id} {'фото' if m.photo else 'видео' if m.video else 'опрос' if m.poll else '-'}"
        def body(m): return (m.poll.poll.question.text + " | " + " / ".join(a.text.text for a in m.poll.poll.answers)) if m.poll else (m.message or "")
        ch = await c.get_entity("PATRONUS_YT")
        async for m in c.iter_messages(ch, limit=120):
            if m.date < now - datetime.timedelta(days=11): break
            w(f"OWN {m.id} {head(m)} | {body(m)}\n"); await media(m, f"out/own/{m.id}")
        s = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        for m in s.messages:
            w(f"SCHED {m.id} {head(m)} | {body(m)}\n"); await media(m, f"out/sched/{m.id}")
        for u in SRC:
            try:
                async for m in c.iter_messages(u, limit=150):
                    if m.date < now - datetime.timedelta(hours=H): break
                    if not HP.search(m.message or ""): continue
                    w(f"SRC {u}/{m.id} {head(m)} | {m.message}\n"); await media(m, f"out/src/{u}_{m.id}")
            except Exception as e: w("ERR", u, repr(e))
asyncio.run(main())
