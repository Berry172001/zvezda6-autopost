# Изучение стиля конкурентов: последние посты ГП-каналов с просмотрами, реакциями, форматом.
import asyncio, os
from telethon import TelegramClient
from telethon.sessions import StringSession
SRC = "harrypotter_hbo garrypotter_hbo i_am_potterhead_hp gaarry_potter Garri_Potter5 hogwartspt harrypotteritsmylif typicalpotterhead potter7books".split()
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        for u in SRC:
            n = 0
            async for m in c.iter_messages(u, limit=60):
                t = (m.message or "").strip()
                med = "фото" if m.photo else "видео" if m.video else "опрос" if m.poll else "док" if m.document else "-"
                if m.poll: t = "ОПРОС: " + m.poll.poll.question.text + " | " + " / ".join(a.text.text for a in m.poll.poll.answers)
                if not t and med == "-": continue
                r = sum(x.count for x in m.reactions.results) if m.reactions else 0
                print(f"P {u}/{m.id} | {m.date:%d.%m %H:%M} | v{m.views} r{r} c{m.replies.replies if m.replies else 0} | {med} | len{len(t)} | " + t.replace("\n", " ⏎ ")[:500], flush=True)
                n += 1
asyncio.run(main())
