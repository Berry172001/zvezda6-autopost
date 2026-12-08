# Снимает из «Отложенных» канала посты в промежутке FROM..TO (ISO, МСК), чтобы поставить новые.
import os, asyncio, datetime
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
async def main():
    a = datetime.datetime.fromisoformat(os.environ.get("FROM", "2026-12-09T00:00:00+03:00")); b = datetime.datetime.fromisoformat(os.environ.get("TO", "2026-12-15T23:59:00+03:00"))
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("PATRONUS_YT")
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        ids = [m.id for m in sch.messages if a <= m.date <= b]
        print("всего в отложенных:", len(sch.messages), "снимаю:", len(ids), flush=True)
        if ids: await c(functions.messages.DeleteScheduledMessagesRequest(peer=ch, id=ids))
asyncio.run(main())
