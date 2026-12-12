import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from posts10 import POSTS
tz = datetime.timezone(datetime.timedelta(hours=3))
out = []
for h, src, body in POSTS:
    n = len(re.sub(r"<[^>]+>", "", body)); assert n <= 1024 and "—" not in body and "–" not in body and "Люси" not in body, src
    out.append(dict(src=src, at=datetime.datetime(2026, 12, 13, h, 0, tzinfo=tz).isoformat(), text=body)); print(h, src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
