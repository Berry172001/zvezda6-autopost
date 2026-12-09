# Удаление постов из ОТЛОЖЕННЫХ: всё, что запланировано раньше BEFORE (UTC ISO). DRY=1 — только список.
import os, asyncio, datetime
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.functions.messages import GetScheduledHistoryRequest, DeleteScheduledMessagesRequest
BEFORE = datetime.datetime.fromisoformat(os.environ.get("BEFORE", "2026-12-13T21:00:00+00:00"))
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("zvezda6_gta")
        r = await c(GetScheduledHistoryRequest(peer=ch, hash=0))
        ms = sorted(r.messages, key=lambda m: m.date)
        kill = [m for m in ms if m.date < BEFORE]
        print("в отложке сообщений:", len(ms), "| удалить:", len(kill), flush=True)
        for m in kill: print(m.date.isoformat()[:16], (m.message or "")[:60].replace("\n", " "), flush=True)
        if kill and not os.environ.get("DRY"):
            await c(DeleteScheduledMessagesRequest(peer=ch, id=[m.id for m in kill]))
            print("УДАЛЕНО", len(kill), flush=True)
        left = (await c(GetScheduledHistoryRequest(peer=ch, hash=0))).messages
        print("осталось в отложке:", len(left), flush=True)
asyncio.run(main())
