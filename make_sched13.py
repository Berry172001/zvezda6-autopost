# 19.12: пропущенные новости на 20-22.12 (posts13)
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from posts13 import POSTS
tz = datetime.timezone(datetime.timedelta(hours=3))
out = []
for d, h, src, body in POSTS:
    at = datetime.datetime(2026, 12, d, int(h), int(h % 1 * 60), tzinfo=tz).isoformat()
    if isinstance(body, dict):
        assert len(body["q"]) <= 255 and len(body["explain"]) <= 200 and all(len(o) <= 100 for o in body["options"])
        out.append(dict(src="QUIZ", at=at, poll=dict(q=body["q"], options=body["options"], correct=body["correct"], explain=body["explain"])))
        print(h, "викторина"); continue
    n = len(re.sub(r"<[^>]+>", "", body)); assert n <= 1024, (src, n)
    assert "—" not in body and "–" not in body and "Люси" not in body, src
    out.append(dict(src=src, at=at, text=body)); print(h, src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
