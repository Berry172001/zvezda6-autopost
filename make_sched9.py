# 12.12: посты на 12.12 (posts9), только русский, 09:00-17:00 МСК
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from posts9 import POSTS
tz = datetime.timezone(datetime.timedelta(hours=3))
out = []
for k, (src, body) in enumerate(POSTS):
    at = datetime.datetime(2026, 12, 13, [11, 9, 13, 15, 17][k], 0, tzinfo=tz).isoformat()
    if isinstance(body, dict):
        out.append(dict(src="QUIZ", at=at, poll=dict(q=body["q"], options=body["options"], correct=body["correct"], explain=body["explain"])))
        assert len(body["q"]) <= 255 and len(body["explain"]) <= 200
        print(at[11:16], "викторина"); continue
    n = len(re.sub(r"<[^>]+>", "", body)); assert n <= 1024, (src, n)
    assert "—" not in body and "–" not in body and "Люси" not in body and "🇺🇸" not in body, src
    out.append(dict(src=src, at=at, text=body)); print(at[11:16], src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
