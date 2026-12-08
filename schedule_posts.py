# Отложенные посты через аккаунт: берёт медиа поста-источника (альбом целиком) и ставит в «Отложенные» канала.
# План — sched.json: [{src: "канал/номер", at: ISO-время, text: HTML}]. Запуск — workflow «schedule» (секреты TG_*).
import os, json, asyncio, datetime, tempfile
from telethon import TelegramClient
from telethon.sessions import StringSession

TARGET = os.environ.get("TARGET", "zvezda6_gta")

async def main():
    plan = json.load(open("sched.json", encoding="utf-8"))
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity(TARGET)
        for it in plan:
            src, num = it["src"].split("/"); num = int(num)
            at = datetime.datetime.fromisoformat(it["at"])
            if at <= datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=10):
                print("ПРОШЛОЕ ВРЕМЯ, ПРОПУСК", it["src"], it["at"], flush=True); continue
            try:
                m = await c.get_messages(src, ids=num)
                if not m: print("НЕТ ИСТОЧНИКА", it["src"]); continue
                ms = [m]
                if m.grouped_id:
                    near = await c.get_messages(src, ids=list(range(num - 10, num + 11)))
                    ms = sorted([x for x in near if x and x.grouped_id == m.grouped_id], key=lambda x: x.id)
                d = tempfile.mkdtemp(); files = []
                for x in ms:
                    if x.photo or x.video or (x.document and (x.document.mime_type or "").startswith(("video", "image"))):
                        files.append(await c.download_media(x, file=d + "/"))
                files = files[:10]
                if not files: print("НЕТ МЕДИА", it["src"]); continue
                cap = [it["text"]] + [""] * (len(files) - 1) if len(files) > 1 else it["text"]
                await c.send_file(ch, files if len(files) > 1 else files[0], caption=cap, parse_mode="html",
                                  schedule=at, supports_streaming=True)
                print("ОК", it["at"][11:16], it["src"], "медиа:", len(files), flush=True)
            except Exception as e:
                print("ОШИБКА", it["src"], repr(e), flush=True)
            await asyncio.sleep(2)

asyncio.run(main())
