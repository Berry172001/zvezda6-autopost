# Разовый пост: бомбочка для ванны, слово под спойлером, в отложенные на 22:10
import os, asyncio, datetime
from telethon import TelegramClient, types, functions
from telethon.sessions import StringSession
from telethon.extensions import html
from telethon.helpers import add_surrogate
from schedule import SIG, HERE, TARGET
TEXT = ("Купили дочке бомбочку для ванны с сюрпризом: какого цвета станет вода, на тот факультет и зачислили 🛁\n\n"
        "Распределяющая Шляпа отдыхает, сегодня всё решает ванна 😄\n\n"
        "Факультет: Когтевран\n\nА вы такие покупали?") + SIG
class Spoiler:
    @staticmethod
    def parse(t):
        s, e = html.parse(t)
        i = add_surrogate(s).find("Когтевран")
        if i >= 0: e = sorted(list(e) + [types.MessageEntitySpoiler(i, 9)], key=lambda x: x.offset)
        return s, e
    unparse = staticmethod(html.unparse)
async def main():
    at = datetime.datetime.fromisoformat("2027-01-02T22:10:00+03:00")
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity(TARGET)
        now = datetime.datetime.now(datetime.timezone.utc)
        late = at <= now + datetime.timedelta(seconds=40)
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        if any("бомбочку" in (m.message or "") for m in sch.messages): print("уже стоит"); return
        files = [os.path.join(HERE, "media", f"bomb{i}.jpg") for i in (1, 2, 3)]
        await c.send_file(ch, files, caption=[TEXT, "", ""], parse_mode=Spoiler, schedule=None if late else at)
        print("отправлено сразу" if late else "в отложенных", now)
        if late: ms = await c.get_messages(ch, limit=4)
        else: ms = (await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))).messages
        for m in ms:
            if late or m.date == at:
                print(m.id, m.date, bool(m.photo), m.grouped_id, repr((m.message or "")[:400]))
                for e in m.entities or []: print("  ", type(e).__name__, repr(add_surrogate(m.message)[e.offset:e.offset+e.length].encode("utf-16","surrogatepass").decode("utf-16")))
asyncio.run(main())
