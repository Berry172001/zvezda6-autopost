# Отправить один пост СРАЗУ (не в отложенные): patronus/now.json {text, file?}
import os, json, asyncio, sys
from telethon import TelegramClient
from telethon.sessions import StringSession
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from nodash import fix
SIG = ('\n\n⚡️ <a href="https://t.me/PATRONUS_YT">Патронус</a> • <a href="https://www.youtube.com/@PatronusHP">YouTube</a> • <a href="https://t.me/+A5TfDnatywIyOTVi">Чат</a>')
async def main():
    it = json.load(open(os.path.join(HERE, "now.json"), encoding="utf-8"))
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        ch = await c.get_entity("PATRONUS_YT"); text = fix(it["text"]) + SIG
        if it.get("file"): m = await c.send_file(ch, os.path.join(HERE, "media", it["file"]), caption=text, parse_mode="html")
        else: m = await c.send_message(ch, text, parse_mode="html", link_preview=it.get("preview", False))
        print("ОТПРАВЛЕНО", m.id, flush=True)
asyncio.run(main())
