import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
async def main():
    async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
        me = await c.get_me()
        print("АККАУНТ:", me.first_name, "@" + str(me.username))
        ch = await c.get_entity("zvezda6_gta")
        try:
            p = await c.get_permissions(ch, me)
            print("АДМИН:", p.is_admin, "СОЗДАТЕЛЬ:", p.is_creator, "ПОСТИТЬ:", getattr(p, "post_messages", None))
        except Exception as e: print("ПРАВА:", repr(e))
asyncio.run(main())
