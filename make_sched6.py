# 09.12: отложка 10.12, 8 постов (posts6)
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from posts6 import POSTS
assert len(POSTS) == 8 and len({s for s, _ in POSTS}) == 8
tz = datetime.timezone(datetime.timedelta(hours=3))
out = []
for k, (src, text) in enumerate(POSTS):
    n = len(re.sub(r"<[^>]+>", "", text)); assert n <= 1024, (src, n)
    assert "—" not in text and "–" not in text and "Люси" not in text, src
    at = datetime.datetime(2026, 12, 10, 8 + 2 * (k % 8), 0, tzinfo=tz)
    out.append(dict(src=src, at=at.isoformat(), text=text))
    print(out[-1]["at"][5:16], src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
