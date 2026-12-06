# 06.12: отложка 08–13.12, 48 постов (posts4a + posts4b), по 8 в день 08:00–22:00 каждые 2 часа (МСК)
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from posts4a import POSTS as A
from posts4b import POSTS as B
POSTS = A + B
assert len(POSTS) == 48 and len({s for s, _ in POSTS}) == 48
tz = datetime.timezone(datetime.timedelta(hours=3))
out = []
for k, (src, text) in enumerate(POSTS):
    n = len(re.sub(r"<[^>]+>", "", text)); assert n <= 1024, (src, n)
    assert "—" not in text and "–" not in text, src
    at = datetime.datetime(2026, 12, 8 + k // 8, 8 + 2 * (k % 8), 0, tzinfo=tz)
    out.append(dict(src=src, at=at.isoformat(), text=text))
    print(out[-1]["at"][5:16], src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
