# Список отложенных постов канала (ничего не меняет)
import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.functions.messages import GetScheduledHistoryRequest
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        r = await c(GetScheduledHistoryRequest(peer=await c.get_entity("zvezda6_gta"), hash=0))
        print("сообщений в отложке:", len(r.messages), flush=True)
        for m in sorted(r.messages, key=lambda m: m.date):
            if m.message: print(m.date.isoformat()[:16], m.message[:50].replace("\n", " "), flush=True)
asyncio.run(main())
