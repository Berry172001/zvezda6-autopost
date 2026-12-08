# Замена постов: сначала ставит новые (ONLY=новые времена), потом удаляет старые на OLD_AT — только если все новые встали.
import os, sys, subprocess, asyncio, datetime
from telethon import TelegramClient, functions
from telethon.sessions import StringSession
HERE = os.path.dirname(os.path.abspath(__file__))
NEW, OLD = open(os.path.join(HERE, "swap.txt")).read().split("\n")[:2]
r = subprocess.run([sys.executable, os.path.join(HERE, "schedule.py")], env=dict(os.environ, ONLY=NEW), capture_output=True, text=True)
print(r.stdout, r.stderr[-2000:], flush=True)
ok = r.stdout.count("\nОК") + r.stdout.startswith("ОК")
need = len(NEW.split(","))
if ok != need:
    print(f"встало {ok} из {need} — старые НЕ удаляю"); sys.exit(1)
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("PATRONUS_YT")
        want = {datetime.datetime.fromisoformat(x).astimezone(datetime.timezone.utc) for x in OLD.split(",")}
        sch = await c(functions.messages.GetScheduledHistoryRequest(peer=ch, hash=0))
        ids = [m.id for m in sch.messages if m.date.replace(second=0, microsecond=0) in want]
        if ids: await c(functions.messages.DeleteScheduledMessagesRequest(peer=ch, id=ids))
        print("удалено старых:", len(ids), "в отложенных было:", len(sch.messages))
asyncio.run(main())
