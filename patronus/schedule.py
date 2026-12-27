# «Патронус»: ставит посты дня в «Отложенные» канала через аккаунт.
# План — patronus/plan.json: [{at, text, src?: "канал/номер", file?: "имя.jpg" (patronus/media), poll?: {q, options, correct, explain}}]
import os, json, asyncio, datetime, tempfile, random
from telethon import TelegramClient, types, functions, errors
from telethon.sessions import StringSession

TARGET = "PATRONUS_YT"
SIG = ('\n\n⚡️ <a href="https://t.me/PATRONUS_YT">Патронус</a> • '
       '<a href="https://www.youtube.com/@PatronusHP">YouTube</a> • '
       '<a href="https://t.me/+A5TfDnatywIyOTVi">Чат</a>')
HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, HERE)
from nodash import fix  # без длинных тире

async def main():
    plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity(TARGET)
        only = os.environ.get("ONLY", "")
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        busy = {m.date.replace(second=0, microsecond=0) for m in sch.messages}
        now = datetime.datetime.now(datetime.timezone.utc)
        print("в отложенных:", len(sch.messages), flush=True)
        for it in plan:
            if only and it["at"] not in only.split(","): continue
            at = datetime.datetime.fromisoformat(it["at"])
            if at <= now + datetime.timedelta(minutes=2) or at.astimezone(datetime.timezone.utc) in busy: continue
            try:
                if "poll" in it:
                    p = it["poll"]
                    poll = types.Poll(id=random.getrandbits(62), question=types.TextWithEntities(p["q"], []),
                                      answers=[types.PollAnswer(types.TextWithEntities(o, []), str(i).encode()) for i, o in enumerate(p["options"])],
                                      quiz="correct" in p, public_voters=False, hash=0, multiple_choice=p.get("multi"))
                    media = (types.InputMediaPoll(poll=poll, correct_answers=[p["correct"]], solution=p.get("explain"), solution_entities=[])
                             if "correct" in p else types.InputMediaPoll(poll=poll))
                    await c.send_message(ch, file=media, schedule=at)
                    print("ОК", it["at"][11:16], "опрос", flush=True); continue
                text = fix(it["text"]) + SIG
                files = []
                if it.get("files"):
                    files = [os.path.join(HERE, "media", f) for f in it["files"]]
                elif it.get("file"):
                    files = [os.path.join(HERE, "media", it["file"])]
                elif it.get("src"):
                    src, num = it["src"].split("/"); num = int(num)
                    m = await c.get_messages(src, ids=num)
                    ms = [m] if m else []
                    if m and m.grouped_id:
                        near = await c.get_messages(src, ids=list(range(num - 10, num + 11)))
                        ms = sorted([x for x in near if x and x.grouped_id == m.grouped_id], key=lambda x: x.id)
                    d = tempfile.mkdtemp()
                    for x in ms:
                        if x.photo or x.video or (x.document and (x.document.mime_type or "").startswith(("video", "image"))):
                            files.append(await c.download_media(x, file=d + "/"))
                    files = files[:10]
                if not files:
                    await c.send_message(ch, text, parse_mode="html", schedule=at, link_preview=False)
                else:
                    cap = [text] + [""] * (len(files) - 1) if len(files) > 1 else text
                    await c.send_file(ch, files if len(files) > 1 else files[0], caption=cap, parse_mode="html", schedule=at, supports_streaming=True)
                print("ОК", it["at"][11:16], it.get("src") or it.get("file") or "текст", "медиа:", len(files), flush=True)
            except errors.ScheduleTooMuchError:
                print("ЛИМИТ 100 — остальное поставлю позже", it["at"], flush=True); break
            except Exception as e:
                print("ОШИБКА", it["at"][11:16], repr(e), flush=True)
            await asyncio.sleep(2)

if __name__ == "__main__":
    asyncio.run(main())
