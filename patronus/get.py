import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for s in os.environ.get("IDS", "garrypotter_hbo/2528 garrypotter_hbo/2526 garrypotter_hbo/2524 garrypotter_hbo/2518 garrypotter_hbo/2491 gaarry_potter/13382 Garri_Potter5/10346 kino_filmach/18403 harrypotter_hbo/1275 garrypotter_hbo/2499 hogwartspt/15499 kino_filmach/18421 harrypotter_hbo/1283 typicalpotterhead/1727 typicalpotterhead/1736 garrypotter_hbo/2497 harrypotter_hbo/1282 harrypotter_hbo/1301 garrypotter_hbo/2505 hdfilmsnews/14697").split():
            u, i = s.split("/"); m = await c.get_messages(u, ids=int(i))
            print("FULL", s, "::", (m.message or "").replace("\n", " ⏎ "), flush=True)
asyncio.run(main())
