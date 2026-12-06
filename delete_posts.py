# Удаление постов канала через аккаунт (альбом — целиком). IDS — номера первых сообщений постов.
import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
IDS = [int(x) for x in os.environ.get("IDS", "283,237,242").split(",")]
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("zvezda6_gta")
        for i in IDS:
            m = await c.get_messages(ch, ids=i)
            if not m: print("нет", i); continue
            ids = [i]
            if m.grouped_id:
                near = await c.get_messages(ch, ids=list(range(i - 10, i + 11)))
                ids = [x.id for x in near if x and x.grouped_id == m.grouped_id]
            print(i, (m.message or "")[:70].replace("\n", " "), "→ удаляю", ids)
            await c.delete_messages(ch, ids)
asyncio.run(main())
