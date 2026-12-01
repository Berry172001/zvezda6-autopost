"""Автопостинг в телеграм-канал «Шестая Звезда» (GitHub Actions, раз в час).
Смотрит каналы-источники → новые посты про GTA → отсев рекламы/18+/дублей → переписывает
бесплатной моделью OpenRouter в нашем стиле → публикует с видео/фото через бота.
Ключи из окружения: TG_BOT_TOKEN, TG_CHANNEL, OPENROUTER_KEY.
  python autopost.py            # обычный запуск
  python autopost.py --dry      # ничего не публикует, печатает, что бы вышло
  python autopost.py --seed     # пометить всё текущее как уже виденное
"""
import datetime, html, json, mimetypes, os, re, sys, time, urllib.request, uuid
from bs4 import BeautifulSoup

SOURCES = ["cybers", "GTA6_6", "gta6deluxe", "viceloot", "igry_na_pk_onlayn", "mir_gta6", "gta6news",
           "gta6info", "igromania", "dtfru", "vgtimes", "kanobu_ru", "iXBTgames"]  # по приоритету; англ./итал. тоже ок — пишем по-русски
# все бесплатные модели OpenRouter, сравнены 29.11 — от лучшей к худшей; openrouter/free сам берёт любую живую
MODELS = ["baidu/ernie-5.5-flash-preview:free", "particle-ai/particle-1:free", "nvidia/nemotron-3-ultra-550b-a55b:free",
          "google/gemma-4-31b-it:free", "google/gemma-4-26b-a4b-it:free", "openrouter/free",
          "nvidia/nemotron-3.5-super-vl:free", "recursive/flint-v1.0:free"]
PER_RUN = int(os.environ.get("PER_RUN", 1))   # публикаций за запуск; остальное — в очередь (state.queue)
MAX_AGE_H = float(os.environ.get("MAX_AGE_H", 72))   # старее — не берём (страховка от завалов)
REACTIONS = "❤ 👍 👎 🔥 😁 🤔 🤯 😱 🤬 👌 🤣 🤨 😭 👀 🗿 😡".split()
SIGN = ('🌴 <a href="https://t.me/zvezda6_gta">Шестая Звезда</a> • '
        '<a href="https://www.youtube.com/@6zvezda6">YouTube</a> • '
        '<a href="https://t.me/+O8kdG43IFwoxMjIy">Чат</a>')
KEY = re.compile(r"gta|гта|rockstar|рокстар|leonida|леонид|vice city|вайс|jason|джейсон|lucia|люси|take-two", re.I)
BAD = re.compile(r"erid|реклам|розыгрыш|разыгрыва|промокод|скидк|купить|магазин|бот @|подпишись на|"
                 r"голы[йе]|обнаж|18\+|секс|порн|nsfw|казино|ставк", re.I)
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")
MSK = datetime.timezone(datetime.timedelta(hours=3))
DRY, SEED = "--dry" in sys.argv, "--seed" in sys.argv
UA = {"User-Agent": "Mozilla/5.0"}


def log(*a): print(*a, flush=True)


def get(url, t=30):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t).read()


# ---------- источники ----------
def scrape(ch):
    soup = BeautifulSoup(get(f"https://t.me/s/{ch}").decode("utf-8", "ignore"), "html.parser")
    out = []
    for m in soup.select(".tgme_widget_message[data-post]"):
        pid = m["data-post"]
        tm = m.select_one(".tgme_widget_message_date time")
        if not tm or not tm.get("datetime"): continue
        txt_el = m.select_one(".tgme_widget_message_text")
        text = txt_el.get_text("\n", strip=True) if txt_el else ""
        vids = [v["src"] for v in m.select("video[src]")]
        photos = []
        for a in m.select(".tgme_widget_message_photo_wrap"):
            s = re.search(r"url\('([^']+)'\)", a.get("style", ""))
            if s: photos.append(s.group(1))
        big_video = bool(m.select(".message_video_play, .tgme_widget_message_video_player")) and not vids
        if big_video and not photos:   # большое видео веб-версия не отдаёт — берём его обложку, чтобы новость не пропала
            for th in m.select(".tgme_widget_message_video_thumb"):
                s2 = re.search(r"url\('([^']+)'\)", th.get("style", ""))
                if s2: photos.append(s2.group(1))
        out.append(dict(id=pid, ch=ch, date=tm["datetime"], text=text, videos=vids, photos=photos, big=big_video))
    return out


def words(t):
    return {w for w in re.findall(r"[a-zа-яё0-9]{4,}", t.lower())}


def similar(a, b):
    A, B = words(a), words(b)
    return len(A & B) / max(1, min(len(A), len(B))) if A and B else 0


# ---------- нейросеть ----------
def llm(prompt, key, check=None):
    for m in MODELS:
        for _ in range(2):
            try:
                body = json.dumps({"model": m, "messages": [{"role": "user", "content": prompt}], "temperature": 0.7}).encode()
                r = json.load(urllib.request.urlopen(urllib.request.Request(
                    "https://openrouter.ai/api/v1/chat/completions", body,
                    {"Authorization": "Bearer " + key, "Content-Type": "application/json"}), timeout=180))
                out = (r["choices"][0]["message"].get("content") or "").strip()
                if out and (check is None or check(out)): return out, m
                if out: log("  модель", m, "→ плохой текст, следующая"); break
            except Exception as e:
                log("  модель", m, "→", e); time.sleep(5)
    return None, None


PATCH = r"(?i)патч|обновлени|хотфикс|patch|update|hotfix"
def is_dup(text, recent, key):
    if any(similar(text, r["src"]) > 0.5 for r in recent): return True
    # про один и тот же патч каналы пишут по 5 раз — за сутки только один пост про патч
    day = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=24)).isoformat(timespec="minutes")
    if re.search(PATCH, text[:300]) and any(re.search(PATCH, r.get("title", "") + " " + r.get("src", "")[:300]) and r.get("at", "9") >= day for r in recent): return True
    if not recent: return False
    lst = "\n".join(f"{i+1}. {r['title']}" for i, r in enumerate(recent[-40:]))
    ans, _ = llm(f"Вот заголовки новостей, которые уже вышли в нашем канале:\n{lst}\n\nНовая новость:\n{text[:800]}\n\n"
                 "Это ТО ЖЕ САМОЕ событие, что одна из них (тот же факт, просто другими словами)? Похожая тема "
                 "(тоже про ПК-порт, тоже про FPS и т.п.), но другой факт — это НЕТ. Тот же патч/обновление, тот же скандал, то же видео, пересказанные с другими подробностями — это ДА. Ответь одним словом: ДА или НЕТ.", key)
    return bool(ans) and ans.strip().upper().startswith("ДА")


PROMPT = """Ты ведёшь телеграм-канал про GTA 6 «Шестая Звезда». Возьми пост-источник КАК ЕСТЬ: тот же смысл, те же факты, та же шутка автора, почти те же слова.
Меняй только оформление: убери чужие подписи, «подписаться», ссылки, упоминания каналов, хештеги, «source». Если источник на английском или итальянском - переведи на русский близко к тексту.
Ничего своего не добавляй: ни фактов, ни шуток, ни мнений, ни «воды». Если в источнике есть шутка или вопрос автора - оставь их.
Формат Telegram HTML, разрешены только теги <b> и <blockquote>.
{rules}
- Первая строка: один эмодзи + <b>заголовок</b> до 70 символов (заголовок источника, если он есть).
- Дальше текст источника короткими абзацами, ключевые цифры в <b>. Перечисление - пункты со значком ▫️.
- В конце <blockquote> с двумя строками «эмодзи - вариант», эмодзи ТОЛЬКО из списка: {r}. Если у источника есть такое голосование - возьми его варианты.
- Абзацы разделяй пустой строкой. По-русски, до 380 символов: если источник длинный - сокращай русский текст, а не английский.
- Не используй длинные тире «—» и «–», только обычный дефис «-».
- После поста отдельной строкой напиши EN: и ниже ТОТ ЖЕ пост на американском английском (перевод) с ТЕМ ЖЕ оформлением
  и <blockquote> с двумя строками голосования с ТЕМИ ЖЕ эмодзи («эмодзи - variant»). Английский - ПОЛНЫЙ перевод русского текста, той же длины, обычными предложениями с артиклями; урезать слова и писать телеграфным стилем запрещено.
Если новость - реклама (приложения, сайта, бота, магазина, канала), анонс чужого видео или выпуска («новости недели», «в новом видео», список тем ролика), розыгрыш, не про игры GTA, или про обнажёнку/18+, ответь одним словом SKIP.
Выведи только текст поста.

НОВОСТЬ:
{t}"""


def fmt_part(post, poll_emojis=None):
    post = re.sub(r"</?(?!b>|/b>|blockquote>|/blockquote>)[a-z][^>]*>", "", post)   # лишние теги
    post = re.sub(r"\n\s*🌴[^\n]*(•|Навигатор|Шестая|GTA 6\s*(\n|$)).*$", "", "\n" + post, flags=re.S).strip()   # чужая подпись (не эмодзи заголовка)
    post = post.replace("—", "-").replace("–", "-")
    post = re.sub(r"[ 	 ]{2,}", " ", post)                                      # колонки из пробелов (мемы) → один пробел                                 # без длинных тире
    for tag in ("b", "blockquote"):                                                   # незакрытые теги
        if post.count(f"<{tag}>") != post.count(f"</{tag}>"): post = re.sub(f"</?{tag}>", "", post)
    # голосование: 2 строки, эмодзи только разрешённые (в английском — те же, что в русском: реакции общие)
    poll, emo = "", []
    bq = re.search(r"<blockquote>(.*?)</blockquote>", post, re.S)
    if bq:
        lines = [l.strip() for l in bq.group(1).strip().splitlines() if l.strip()]
        post = post.replace(bq.group(0), "").strip()
        emo = [next((e for e in REACTIONS if l.replace("️", "").startswith(e.replace("️", ""))), None) for l in lines]
        if len(lines) == 2 and all(emo):
            if poll_emojis:
                lines = [pe + l[len(e):] if e != pe else l for l, e, pe in zip(lines, emo, poll_emojis)]
                emo = poll_emojis
            poll = "<blockquote>" + "\n".join(lines) + "</blockquote>"
        else: emo = []
    # абзацы через пустую строку (пункты ▫️ подряд)
    parts, buf = [], []
    for ln in [l.strip() for l in post.splitlines() if l.strip()]:
        if ln.startswith("▫") and buf and (buf[-1].startswith("▫") or buf[-1].endswith(":")): buf.append(ln); continue
        if buf: parts.append("\n".join(buf))
        buf = [ln]
    if buf: parts.append("\n".join(buf))
    return "\n\n".join(parts), poll, emo


def bad_extra(o, t):
    """Брак: вставки из правил не по теме, неверный сленг, подборка как обновление."""
    ru = o.split("EN:")[0]
    if re.search(r"(?i)19 ноября|november 19", o) and not re.search(r"(?i)19 ноября|november 19|релиз|вышла|launch", t): return True
    if re.search(r"(?i)пк-верси\w* (по-прежнему |ещё |пока )?нет|no pc version", o) and not re.search(r"(?i)пк|pc", t): return True
    if re.search(r"(?i)вертол|helicopter", o) and not re.search(r"(?i)вертол|helicopter|heli", t): return True
    if re.search(r"(?i)в игре (появил|свеж|нов)", ru) and not re.search(r"(?i)обновлен|патч|update|добавил", t): return True
    return False


RULES = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rules.txt"), encoding="utf-8").read().strip()
BAD_RELEASE = r"(?i)(жд[её]м|дожд[её]мся|ждать|жду|ожида\w*) (релиз|выход|игр|трейлер)|к релизу|полирует игру|до (релиза|выхода)|когда выйдет|wait(ing)? for (the )?(release|game|launch)|until (the )?(release|launch)"


def clean(post):
    post = re.sub(r"```\w*", "", post).strip()
    en = ""
    m = re.search(r"(?im)^\s*(?:\*\*)?EN\s*:(?:\*\*)?\s*", post)
    if m:
        en = post[m.end():].strip()
        post = post[:m.start()].strip()
    ru, ru_poll, emo = fmt_part(post)
    if len(re.sub(r"<[^>]+>", "", ru)) < 60: return ""   # пустой пост — брак
    en_body, en_poll, _ = fmt_part(en, emo or None) if en else ("", "", [])
    if not ru_poll: en_poll = ""
    if len(en_body) < 40: en_body = en_poll = ""
    if en_body: en_body = "🇺🇸 " + en_body
    full = lambda *x: "\n\n".join(y for y in (ru, ru_poll) + x + (SIGN,) if y)
    out = full(en_body, en_poll)          # только целиком: русский + голосование + английский + голосование
    return out if (ru_poll and en_body and en_poll and len(out) <= 1024) else ""


# ---------- публикация ----------
def tg(method, fields, files=None):
    b = uuid.uuid4().hex; body = b""
    for k, v in fields.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    for k, (name, data) in (files or {}).items():
        body += (f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{name}"\r\n'
                 f'Content-Type: {mimetypes.guess_type(name)[0] or "application/octet-stream"}\r\n\r\n').encode() + data + b"\r\n"
    body += f"--{b}--\r\n".encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{os.environ['TG_BOT_TOKEN']}/{method}", body,
                                 {"Content-Type": f"multipart/form-data; boundary={b}"})
    try: return json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e: return json.load(e)


def user_videos(pid):
    """Видео поста-источника через аккаунт пользователя (веб-версия большие видео не отдаёт)."""
    if not os.environ.get("TG_SESSION"): return []
    try:
        import asyncio, subprocess, tempfile
        from telethon import TelegramClient
        from telethon.sessions import StringSession
        ch, num = pid.split("/"); num = int(num)
        async def go():
            async with TelegramClient(StringSession(os.environ["TG_SESSION"]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]) as c:
                m = await c.get_messages(ch, ids=num)
                if not m: return []
                ms = [m]
                if m.grouped_id:   # альбом
                    near = await c.get_messages(ch, ids=list(range(num - 9, num + 10)))
                    ms = [x for x in near if x and x.grouped_id == m.grouped_id]
                out, d = [], tempfile.mkdtemp()
                for x in ms:
                    if x.video or x.photo or (x.document and (x.document.mime_type or "").startswith("video")):
                        out.append(await c.download_media(x, file=d + "/"))
                return out[:6]
        files = asyncio.run(go())
        res = []
        for f in files:
            if os.path.getsize(f) > 48 * 1024 * 1024 and not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):   # сжать под лимит бота
                dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout or 60)
                kbps = max(300, int(44 * 8 * 1024 / max(dur, 1)) - 128)
                g = f + ".small.mp4"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-vf", "scale='min(1280,iw)':-2", "-c:v", "libx264", "-preset", "veryfast",
                                "-b:v", f"{kbps}k", "-maxrate", f"{kbps}k", "-bufsize", f"{2*kbps}k", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", g], check=True)
                f = g
            if os.path.getsize(f) <= 49 * 1024 * 1024: res.append(f)
        log("  видео через аккаунт:", pid, len(res))
        return res
    except Exception as e:
        log("  видео через аккаунт не скачалось:", pid, e)
        return []


def publish(text, media):
    ch = os.environ["TG_CHANNEL"]
    files = {}
    items = []
    for i, (kind, url) in enumerate(media[:6]):
        if kind == "file": data = open(url, "rb").read(); kind = "photo" if url.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) else "video"
        else: data = get(url, 120)
        if len(data) > 48 * 1024 * 1024: continue
        name = f"f{i}.mp4" if kind == "video" else f"f{i}.jpg"
        files[f"f{i}"] = (name, data)
        items.append(dict(type=kind, media=f"attach://f{i}"))
    if not items: return None
    if len(items) == 1:
        k = items[0]["type"]
        return tg("send" + k.capitalize(), {"chat_id": ch, "caption": text, "parse_mode": "HTML"}, {k: files["f0"]})
    items[0].update(caption=text, parse_mode="HTML")
    return tg("sendMediaGroup", {"chat_id": ch, "media": json.dumps(items)}, files)


def main():
    st = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {"seen": [], "posted": []}
    seen = set(st["seen"]); now = datetime.datetime.now(MSK)
    posts = []
    for ch in SOURCES:
        try: posts += scrape(ch)
        except Exception as e: log("источник", ch, "→", e)
    new = [p for p in posts if p["id"] not in seen]
    if SEED:
        st["seen"] = sorted(seen | {p["id"] for p in posts})[-3000:]
        json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return log("помечено как виденное:", len(posts))
    log(f"новых постов: {len(new)}")
    new_ok = new
    key = os.environ["OPENROUTER_KEY"]
    done = 0
    order = sorted(new_ok, key=lambda p: p["date"])
    queue = st.setdefault("queue", [])
    for p in order:
        seen.add(p["id"])
        age = (now - datetime.datetime.fromisoformat(p["date"])).total_seconds() / 3600
        t = p["text"]
        why = ("старый" if age > MAX_AGE_H else "короткий" if len(t) < 60 else "не про GTA" if not KEY.search(t)
               else "реклама/18+" if BAD.search(t) else "")
        media = [("video", u) for u in p["videos"]] or [("photo", u) for u in p["photos"]]
        if media and media[0][0] == "photo":   # заглушка спойлера / мыло: веб отдаёт размытую картинку ~2 КБ
            try: tiny = len(get(media[0][1], 30)) < 12000
            except Exception: tiny = False
            if tiny: p["big"] = True; log("  картинка-заглушка (спойлер), ждёт аккаунт:", p["id"])
        if not why and not media: why = "без медиа" + (" (видео большое)" if p["big"] else "")
        if why: log("  мимо", p["id"], "—", why); continue
        recent = st["posted"][-60:] + [dict(src=q["src"], title=q["title"]) for q in queue]
        if re.search(r"(?i)новости недели|в новом (видео|выпуске)|смотрите (наше|новое) видео|скачать приложение", t): log("  реклама/чужое видео:", p["id"]); continue
        if re.search(r"(?i)собрали (новую |очередную )?пачку", t): log("  подборка машин (текст источника не совпадает с картинками):", p["id"]); continue
        if not p["videos"] and not p["big"] and re.search(r"(?i)(показал\w*|опубликовал\w*|вышел|выложил\w*|появил\w*)[^.\n]{0,40}(геймпле\w*|видео|ролик\w*|трейлер\w*|запис\w*)|озвучк", t):
            log("  новость про видео, а у источника только картинка:", p["id"]); continue
        if is_dup(t, recent, key): log("дубль:", p["id"]); continue
        good = lambda o: o.strip().upper().startswith("SKIP") or (
            "<b>" in o and "вариант" not in o.lower() and not re.search(BAD_RELEASE, o) and not (re.search(r"(?i)онлайн|online", o) and not re.search(r"(?i)онлайн|online", t)) and not (re.search(r"(?i)(нас|нам|мы)", o.split("EN:")[0]) and not re.search(r"(?i)(нас|нам|мы)", t)) and not bad_extra(o, t) and 80 < len(o) < 1400 and bool(clean(o)))
        out, model = llm(PROMPT.format(r=" ".join(REACTIONS), t=t[:2500], rules=RULES), key, good)
        if not out or out.strip().upper().startswith("SKIP") or len(out) < 80: log("пропуск:", p["id"]); continue
        text = clean(out)
        if not text: log("пустой текст:", p["id"]); continue
        if len(text) > 1024: log("слишком длинно:", p["id"]); continue
        title = re.sub(r"<[^>]+>", "", text.splitlines()[0])[:120]
        log(f"\n=== {p['id']} [{model}] медиа {len(media)} → в очередь\n{text}\n")
        queue.append(dict(id=p["id"], text=text, media=media, src=t[:600], title=title, big=bool(p["big"])))
    log(f"в очереди: {len(queue)}, из них ждут видео: {sum(1 for x in queue if x.get('big'))}")
    has_user = bool(os.environ.get("TG_SESSION"))
    while done < PER_RUN and not DRY:
        # пост с большим видео ждёт, пока подключён аккаунт Telegram (не выходит с обложкой)
        i = next((k for k, x in enumerate(queue) if has_user or not x.get("big")), None)
        if i is None: break
        q = queue.pop(i)
        media = [tuple(m) for m in q["media"]]
        if q.get("big"):
            vids = user_videos(q["id"])
            if vids: media = [("file", v) for v in vids]
        r = publish(q["text"], media)
        if r and r.get("ok"):
            done += 1
            st["posted"].append(dict(src=q["src"], title=q["title"], id=q["id"], at=now.isoformat(timespec="minutes")))
            log("опубликовано", q["id"])
        else: log("ошибка публикации:", q["id"], r and r.get("description"))
    if not DRY:
        st["seen"] = sorted(seen)[-3000:]; st["posted"] = st["posted"][-300:]
        json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
