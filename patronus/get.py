import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for s in os.environ.get("IDS", "harrypotter_hbo/1310 harrypotter_hbo/1278 garrypotter_hbo/2510 garrypotter_hbo/2509 harrypotter_hbo/1277").split():
            u, i = s.split("/"); m = await c.get_messages(u, ids=int(i))
            print("FULL", s, "::", (m.message or "").replace("\n", " ⏎ "), flush=True)
asyncio.run(main())
