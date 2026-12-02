# Правит уже стоящие в «Отложенных» посты: текст берётся из plan.json/plan0.json (уже без длинных тире) по времени поста.
import os, json, asyncio, datetime, random
from telethon import TelegramClient, types, functions, errors
from telethon.sessions import StringSession
from telethon.extensions import html
from schedule import SIG, TARGET, HERE  # noqa
async def main():
    plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8")) + json.load(open(os.path.join(HERE, "plan0.json"), encoding="utf-8"))
    by = {datetime.datetime.fromisoformat(p["at"]).astimezone(datetime.timezone.utc): p for p in plan}
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity(TARGET)
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        n = 0
        for m in sch.messages:
            p = by.get(m.date.replace(second=0, microsecond=0))
            if not p: continue
            if isinstance(m.media, types.MessageMediaPoll):
                poll = m.media.poll
                txt = poll.question.text + " ".join(a.text.text for a in poll.answers) + (m.media.results.solution or "" if m.media.results else "")
                if "—" not in txt or "poll" not in p: continue
                q = p["poll"]
                await c(functions.messages.DeleteScheduledMessagesRequest(peer=ch, id=[m.id]))
                np = types.Poll(id=random.getrandbits(62), question=types.TextWithEntities(q["q"], []), answers=[types.PollAnswer(types.TextWithEntities(o, []), str(i).encode()) for i, o in enumerate(q["options"])], quiz="correct" in q, public_voters=False, hash=0)
                media = types.InputMediaPoll(poll=np, correct_answers=[q["correct"]], solution=q.get("explain"), solution_entities=[]) if "correct" in q else types.InputMediaPoll(poll=np)
                await c.send_message(ch, file=media, schedule=m.date); n += 1
                print("ОПРОС", m.date, flush=True); continue
            if not m.message or "—" not in m.message or "text" not in p: continue
            new = p["text"] + SIG
            while True:
                try:
                    await c(functions.messages.EditMessageRequest(peer=ch, id=m.id, message=html.parse(new)[0], entities=html.parse(new)[1], schedule_date=m.date, no_webpage=True)); break
                except errors.FloodWaitError as e:
                    print("ждём", e.seconds, flush=True); await asyncio.sleep(e.seconds + 3)
            n += 1; print("ПРАВКА", m.date, flush=True)
            await asyncio.sleep(4)
        # уже вышедшие посты канала (последние 30)
        for m in await c.get_messages(ch, limit=30):
            p = by.get(m.date.replace(minute=0, second=0, microsecond=0))
            if p and m.message and "—" in m.message and "text" in p:
                new = p["text"] + SIG
                await c.edit_message(ch, m.id, new, parse_mode="html", link_preview=False); n += 1; print("ПРАВКА ВЫШЕДШЕГО", m.id, flush=True)
        print("исправлено:", n)
asyncio.run(main())
