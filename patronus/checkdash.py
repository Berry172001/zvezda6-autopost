import os, asyncio
from telethon import TelegramClient, functions, types
from telethon.sessions import StringSession
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("PATRONUS_YT")
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        bad = 0
        for m in sch.messages:
            t = m.message or ""
            if isinstance(m.media, types.MessageMediaPoll):
                p = m.media.poll; t = p.question.text + " ".join(a.text.text for a in p.answers)
            if "—" in t: bad += 1; print("ТИРЕ", m.date, t[:60])
        recent = await c.get_messages(ch, limit=10)
        for m in recent:
            if m.message and "—" in m.message: bad += 1; print("ТИРЕ В ВЫШЕДШЕМ", m.id, m.date, m.message[:60])
        print("отложенных:", len(sch.messages), "с тире:", bad)
asyncio.run(main())
