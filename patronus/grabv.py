import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    os.makedirs("out/v", exist_ok=True)
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for s in os.environ["POSTS"].split(","):
            u, n = s.split("/"); m = await c.get_messages(u, ids=int(n))
            await c.download_media(m, file=f"out/v/{u}_{n}.mp4")
asyncio.run(main())
