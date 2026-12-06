# 06.12: отложка на 07.12 — 8 постов, 08:00–22:00 каждые 2 часа (МСК). Источники проверены по всем постам канала (1–292).
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from autopost import SIGN
q = lambda p: "<blockquote>" + "\n".join(p) + "</blockquote>"
P = lambda ru, rp, en, ep: f"{ru}\n\n{q(rp)}\n\n🇺🇸 {en}\n\n{q(ep)}\n\n{SIGN}"
POSTS = [
 ("viceloot/169", P("🚌 <b>Шериф в Аризоне сравнил угон школьного автобуса с GTA VI</b>\n\n15-летний школьник угнал автобус и устроил погоню с полицией на высокой скорости. Чтобы остановить подростка, шерифу пришлось <b>протаранить автобус своим пикапом</b>.\n\nКак вам выбор тачки для побега?",
   ["😂 - Идеально для громких новостей", "🤯 - Мог бы взять что-то побыстрее"],
   "🚌 <b>An Arizona sheriff compared a school bus theft to GTA VI</b>\n\nA 15-year-old student stole a bus and led police on a high-speed chase. To stop the teen, the sheriff had to <b>ram the bus with his pickup truck</b>.\n\nWhat do you think of his getaway ride?",
   ["😂 - Perfect for making headlines", "🤯 - He could've picked something faster"])),
 ("gta6news/3399", P("🏆 <b>Разработчики других студий в восторге от GTA 6</b>\n\n▫️ Режиссёр роликов The Witcher 4: «Как будто заглянул в будущее разработки игр»\n▫️ Бывший разработчик Naughty Dog: игра произведёт революцию в индустрии\n▫️ Глава CD Projekt RED: «Шедевр»\n▫️ Креативный директор Cyberpunk: «Величайшее художественное достижение в истории»\n▫️ Геймдиректор Naughty Dog сравнил игру с пирамидами Гизы: у каждого NPC свои реплики и реакции",
   ["🔥 - Заслуженно", "🤔 - Перехвалили"],
   "🏆 <b>Developers from other studios are amazed by GTA 6</b>\n\n▫️ The Witcher 4 cinematic director: \"Like looking into the future of game development\"\n▫️ A former Naughty Dog developer: the game will revolutionize the industry\n▫️ CD Projekt RED's CEO: \"A masterpiece\"\n▫️ Cyberpunk's creative director: \"The single greatest artistic achievement in history\"\n▫️ A Naughty Dog game director compared it to the Great Pyramids: every NPC has its own lines and reactions",
   ["🔥 - Well deserved", "🤔 - It's overpraised"])),
 ("cybers/40798", P("💣 <b>Как зачистить базу бандитов в GTA 6 без единого выстрела</b>\n\nНужно натравить на них полицию:\n\n▫️ Бросьте заряд C4 возле лагеря, отойдите подальше и взорвите\n▫️ На шум приедет полиция, и бандиты разбегутся\n▫️ Вас как виновника взрыва вычислить не успеют\n\nДальше спокойно заходите на базу и забирайте добычу.",
   ["😈 - Гениально, попробую", "🔫 - Я лучше по старинке"],
   "💣 <b>How to clear a gang base in GTA 6 without firing a shot</b>\n\nJust sic the cops on them:\n\n▫️ Throw a C4 charge near the camp, back off and blow it up\n▫️ The noise brings the police, and the gang scatters\n▫️ Nobody figures out you set off the blast\n\nThen just walk into the base and grab the loot.",
   ["😈 - Genius, I'll try it", "🔫 - I'll do it the old way"])),
 ("gta6news/3404", P("🎭 <b>Актёр Рауля Баутисты чуть не отказался от роли в GTA 6</b>\n\n▫️ Четыре года назад Мэнни Перес чуть не отказался: были съёмки, а в игры он не играл\n▫️ Ему предложили роль обаятельного венесуэльского главаря банды\n▫️ Узнав, что это GTA 6, он спросил племянника-геймера, а тот ответил: «Мы ждали эту игру 13 лет»\n\nПосле этого Мэнни сразу согласился.",
   ["❤ - Рауль - топ персонаж", "😁 - Спасибо племяннику"],
   "🎭 <b>Raul Bautista's actor almost turned down his GTA 6 role</b>\n\n▫️ Four years ago, Manny Perez almost said no: he had film projects and didn't play games\n▫️ He was offered the role of a charming Venezuelan gang leader\n▫️ When he found out it was GTA 6, he asked his gamer nephew, who said: \"We've been waiting 13 years for that game\"\n\nAfter that, Manny signed on right away.",
   ["❤ - Raul is a great character", "😁 - Thanks to the nephew"])),
 ("GTA6_6/1140", P("👀 <b>Слухи о GTA 6 Online</b>\n\nИсточник неизвестен, так что относитесь с осторожностью:\n\n▫️ Для владельцев игры онлайн бесплатный, отдельно - <b>$39,99</b>\n▫️ Нет соло и приватных лобби\n▫️ На старте без казино\n▫️ Новые машины и одежда каждую неделю, крупные обновления раз в месяц\n▫️ Ограбления будут\n▫️ Других игроков можно заковать в наручники и спрятать в багажник\n▫️ Можно обниматься и держаться за руки",
   ["🔥 - Жду онлайн", "🤨 - Без соло-лобби не то"],
   "👀 <b>Rumors about GTA 6 Online</b>\n\nThe source is unknown, so take it with a grain of salt:\n\n▫️ Online is free for game owners, or <b>$39.99</b> on its own\n▫️ No solo or private lobbies\n▫️ No casino at launch\n▫️ New cars and clothes every week, bigger updates every month\n▫️ Heists are in\n▫️ You can handcuff other players and stuff them in a trunk\n▫️ You can hug and hold hands",
   ["🔥 - Can't wait for Online", "🤨 - No solo lobbies is a dealbreaker"])),
 ("gta6news/3402", P("😰 <b>NPC в GTA 6 могут словить паническую атаку при ограблении</b>\n\nЕсли во время ограбления магазина помочь продавцу успокоиться, он не станет вызывать полицию.",
   ["🤯 - Вот это детали", "😁 - Самый вежливый грабитель"],
   "😰 <b>NPCs in GTA 6 can have a panic attack during a robbery</b>\n\nIf you help the clerk calm down during a store robbery, they won't call the cops.",
   ["🤯 - The detail is insane", "😁 - The politest robber ever"])),
 ("gta6news/3409", P("👀 <b>Кто такие девушки из первого трейлера GTA 6</b>\n\nС первого трейлера прошло три года, и теперь ясно, кто они в игре:\n\n▫️ <b>Девушка на балконе</b> - многие думали, что это Лусия, но она известная в игре модель. Джейсон и Лусия даже узнают её в одной из миссий\n▫️ <b>Девушка в грязи</b> - обычная NPC, которая тусуется у клуба Thrillbilly Mud Club",
   ["🔥 - Помню их из трейлера", "🤔 - Думал, это Лусия"],
   "👀 <b>Who the girls from the first GTA 6 trailer are</b>\n\nIt's been three years since the first trailer, and now we know who they are in the game:\n\n▫️ <b>The balcony girl</b>: many thought she was Lucia, but she's a famous in-game model. Jason and Lucia even recognize her in one of the missions\n▫️ <b>The mud girl</b>: a regular NPC who hangs out at the Thrillbilly Mud Club",
   ["🔥 - I remember them from the trailer", "🤔 - I thought it was Lucia"])),
 ("cybers/40753", P("😎 <b>Лучшее появление Джейсона перед Лусией</b>\n\nДжейсон прилетел к Лусии на тачке прямо по воздуху. Вот как надо приезжать на свидание.",
   ["🔥 - Красавчик", "🤣 - Лусия в шоке"],
   "😎 <b>Jason's best entrance in front of Lucia</b>\n\nJason flew in to Lucia in his car, straight through the air. That's how you show up for a date.",
   ["🔥 - What a legend", "🤣 - Lucia is shocked"])),
]
start = datetime.datetime(2026, 12, 7, 8, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))
out = []
for k, (src, text) in enumerate(POSTS):
    n = len(re.sub(r"<[^>]+>", "", text)); assert n <= 1024, (src, n)
    assert "—" not in text and "–" not in text, src
    out.append(dict(src=src, at=(start + datetime.timedelta(hours=2 * k)).isoformat(), text=text))
    print(out[-1]["at"][11:16], src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
