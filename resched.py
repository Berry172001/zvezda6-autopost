# Перенос отложенных постов на сетку: каждые STEP часов с FIRST до LAST (МСК), порядок сохраняется.
# Пост = все сообщения с одинаковым временем (альбом, опрос). DRY=1 — только показать.
import os, asyncio, datetime
from telethon import TelegramClient, errors
from telethon.sessions import StringSession
from telethon.tl.functions.messages import GetScheduledHistoryRequest, EditMessageRequest
MSK = datetime.timezone(datetime.timedelta(hours=3))
STEP, FIRST, LAST = int(os.environ.get("STEP", 2)), int(os.environ.get("FIRST", 8)), int(os.environ.get("LAST", 22))
def slots():
    t = datetime.datetime.now(MSK) + datetime.timedelta(minutes=20)
    t = t.replace(minute=0, second=0, microsecond=0) + datetime.timedelta(hours=1)
    while True:
        if FIRST <= t.hour <= LAST and (t.hour - FIRST) % STEP == 0: yield t
        t += datetime.timedelta(hours=1)
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("zvezda6_gta")
        ms = (await c(GetScheduledHistoryRequest(peer=ch, hash=0))).messages
        groups = {}
        for m in ms: groups.setdefault(m.grouped_id or -m.id, []).append(m)
        sl = slots()
        for k in sorted(groups, key=lambda k: (groups[k][0].date, min(m.id for m in groups[k]))):
            new = next(sl); g = groups[k]; d = g[0].date
            txt = next((m.message for m in g if m.message), "опрос")[:40].replace("\n", " ")
            print(d.astimezone(MSK).strftime("%d.%m %H:%M"), "->", new.strftime("%d.%m %H:%M"), len(g), txt, flush=True)
            if os.environ.get("DRY") or new == d: continue
            for m in g:
                try:
                    await c(EditMessageRequest(peer=ch, id=m.id, schedule_date=new))
                except errors.MessageNotModifiedError:
                    pass
                await asyncio.sleep(1.5)
        print("готово", flush=True)
asyncio.run(main())
