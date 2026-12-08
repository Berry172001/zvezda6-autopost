import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for s in os.environ.get("IDS", "harrypotter_hbo/1393 harrypotter_hbo/1392 harrypotter_hbo/1390 harrypotter_hbo/1382 harrypotter_hbo/1381 harrypotter_hbo/1378 harrypotter_hbo/1379 harrypotter_hbo/1380 harrypotter_hbo/1375 harrypotter_hbo/1373 harrypotter_hbo/1368 harrypotter_hbo/1367 garrypotter_hbo/2622 garrypotter_hbo/2621 garrypotter_hbo/2616 garrypotter_hbo/2614 garrypotter_hbo/2613 garrypotter_hbo/2599 garrypotter_hbo/2596 garrypotter_hbo/2595 garrypotter_hbo/2592 garrypotter_hbo/2587 garrypotter_hbo/2568 garrypotter_hbo/2570 i_am_potterhead_hp/11970 i_am_potterhead_hp/11968 i_am_potterhead_hp/11967 typicalpotterhead/1822 typicalpotterhead/1831 potter7books/3102 hogwartspt/15625 gaarry_potter/13464").split():
            u, i = s.split("/"); m = await c.get_messages(u, ids=int(i))
            print("FULL", s, "::", (m.message or "").replace("\n", " ⏎ "), flush=True)
asyncio.run(main())
