# 02.12 днём: 4 новых поста в отложку (вручную), с 15:00 МСК
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from autopost import SIGN
q = lambda p: "<blockquote>" + "\n".join(p) + "</blockquote>"
P = lambda ru, rp, en, ep: f"{ru}\n\n{q(rp)}\n\n🇺🇸 {en}\n\n{q(ep)}\n\n{SIGN}"
POSTS = [
 ("gta6news/3386", P("🎬 <b>Актёр Андреса де Леона рассказал сыну о роли спустя 5 лет</b>\n\nЭдди Мартинес, сыгравший Андреса де Леона, впервые сказал сыну - фанату GTA 6, - что играет этого персонажа. Он работал над игрой 5 лет и смог признаться, только когда истёк срок NDA.\n\nПо NDA о роли нельзя рассказывать никому, даже семье и близким друзьям.",
   ["❤ - Трогательно", "🤯 - Молчать 5 лет - это сила"],
   "🎬 <b>Andres de Leon's actor told his son about the role after 5 years</b>\n\nEddie Martinez, who plays Andres de Leon, told his son, a GTA 6 fan, for the first time that he plays the character. He worked on the game for 5 years and could only reveal it once his NDA expired.\n\nUnder an NDA, you can't tell anyone about your role, not even family or close friends.",
   ["❤ - That's touching", "🤯 - Staying quiet for 5 years takes willpower"])),
 ("gta6news/3387", P("🖼 <b>Все 37 загрузочных артов GTA 6</b>\n\nВсе 37 артов с экранов загрузки GTA 6, которые почти никто не увидит - игра грузится слишком быстро.",
   ["🔥 - Арты топ", "😁 - Ни одного не успел разглядеть"],
   "🖼 <b>All 37 GTA 6 loading screen artworks</b>\n\nAll 37 GTA 6 loading screen artworks that hardly anyone will see, because the game loads so fast.",
   ["🔥 - The art is amazing", "😁 - Never had time to see a single one"])),
 ("gta6deluxe/2573", P("😆 <b>Инициалы Джейсона и Лусии на дереве Старого Голиафа</b>\n\nКак это сделать:\n\n▫️ Приезжайте к дереву - место на карте есть на картинке\n▫️ Отсканируйте его через WAINK, чтобы засчитать достопримечательность\n▫️ Возьмите нож и Лусию, к дереву подходите, держась за руки\n▫️ Осмотрите дерево (L2/LT) - с другой стороны появится опция вырезать сердце\n\nПосле этого отношения с Лусией заметно улучшатся.",
   ["❤ - Романтика", "😁 - Пойду вырежу"],
   "😆 <b>Jason and Lucia's initials on the Old Goliath tree</b>\n\nHere's how:\n\n▫️ Drive to the tree - its spot on the map is in the picture\n▫️ Scan it with WAINK to count it as a landmark\n▫️ Bring a knife and Lucia, and walk up to the tree holding hands\n▫️ Inspect the tree (L2/LT) - the option to carve a heart appears on the other side\n\nAfter that, your relationship with Lucia gets a noticeable boost.",
   ["❤ - So romantic", "😁 - Going to carve one now"])),
 ("mir_gta6/1099", P("😎 <b>Джейсон Аура Дюваль</b>\n\nАуры у Джейсона - через край.",
   ["🔥 - Аура +1000", "🗿 - Сигма"],
   "😎 <b>Jason Aura Duval</b>\n\nJason's aura is off the charts.",
   ["🔥 - Aura +1000", "🗿 - Sigma"])),
]
start = datetime.datetime(2026, 12, 2, 15, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))
out = []
for k, (src, text) in enumerate(POSTS):
    n = len(re.sub(r"<[^>]+>", "", text)); assert n <= 1024, (src, n)
    assert "—" not in text and "–" not in text, src
    out.append(dict(src=src, at=(start + datetime.timedelta(minutes=30 * k)).isoformat(), text=text))
    print(out[-1]["at"][11:16], src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
st = json.load(open("state.json", encoding="utf-8"))
st["seen"] = sorted(set(st["seen"]) | {p["src"] for p in out})[-3000:]
for p in out:
    st["posted"].append(dict(src=re.sub(r"<[^>]+>", "", p["text"])[:600], title=re.sub(r"<[^>]+>", "", p["text"].splitlines()[0])[:120], id=p["src"], at=p["at"][:16] + "+03:00"))
json.dump(st, open("state.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
