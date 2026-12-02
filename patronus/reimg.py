# Меняет картинку у уже стоящих в «Отложенных» постов: plan.json/plan0.json → file "web/..." (просьба 03.12: картинки из интернета вместо кадров из фильмов).
import os, json, asyncio, datetime
from telethon import TelegramClient, types, functions, errors
from telethon.sessions import StringSession
from telethon.extensions import html
from schedule import SIG, TARGET, HERE
from nodash import fix
async def main():
    plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8")) + json.load(open(os.path.join(HERE, "plan0.json"), encoding="utf-8"))
    by = {datetime.datetime.fromisoformat(p["at"]).astimezone(datetime.timezone.utc): p for p in plan if str(p.get("file", "")).startswith("web/")}
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity(TARGET)
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        n = 0
        for m in sch.messages:
            p = by.get(m.date.replace(second=0, microsecond=0))
            if not p or not m.photo: continue
            up = await c.upload_file(os.path.join(HERE, "media", p["file"]))
            text, ents = html.parse(fix(p["text"]) + SIG)
            while True:
                try:
                    await c(functions.messages.EditMessageRequest(peer=ch, id=m.id, message=text, entities=ents, media=types.InputMediaUploadedPhoto(file=up), schedule_date=m.date)); break
                except errors.FloodWaitError as e:
                    print("ждём", e.seconds, flush=True); await asyncio.sleep(e.seconds + 3)
            n += 1; print("КАРТИНКА", m.date, p["file"], flush=True); await asyncio.sleep(4)
        print("заменено:", n)
asyncio.run(main())
