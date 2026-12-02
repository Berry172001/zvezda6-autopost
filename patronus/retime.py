# Новый ритм (02.12): 5 постов в день (08, 13, 16, 19, 21:30 МСК). Удаляет из «Отложенных» всё начиная с 03.12 и ставит заново по plan.json.
import os, asyncio, datetime, sys
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import schedule

FROM = datetime.datetime(2026, 12, 3, 0, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))

async def clear():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity(schedule.TARGET)
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        ids = [m.id for m in sch.messages if m.date >= FROM]
        for i in range(0, len(ids), 50):
            await c(functions.messages.DeleteScheduledMessagesRequest(peer=ch, id=ids[i:i + 50]))
        print("удалено отложенных:", len(ids), "осталось:", len(sch.messages) - len(ids), flush=True)

asyncio.run(clear())
asyncio.run(schedule.main())
