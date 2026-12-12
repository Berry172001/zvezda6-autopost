# Отправить сейчас отложенный пост «Загружаю новое видео» (Видео 9)
import os, asyncio
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("PATRONUS_YT")
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        ids = [m.id for m in sch.messages if (getattr(m, "message", "") or "").startswith("🎬 Новое видео на канале: «Семья Блэков»")]
        print("найдено", ids, flush=True)
        if len(ids) == 1:
            await c(functions.messages.SendScheduledMessagesRequest(peer=ch, id=ids)); print("ОТПРАВЛЕНО")
asyncio.run(main())
