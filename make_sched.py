# 02.12: отложенные посты, написанные вручную (не нейронкой). Собирает sched.json для schedule_posts.py.
import json, re, datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
from autopost import SIGN
q = lambda p: "<blockquote>" + "\n".join(p) + "</blockquote>"
P = lambda ru, rp, en, ep: f"{ru}\n\n{q(rp)}\n\n🇺🇸 {en}\n\n{q(ep)}\n\n{SIGN}"
POSTS = [
 ("viceloot/138", P("👀 <b>Программист из Екатеринбурга работал над GTA 6</b>\n\nДмитрий Шамриков рассказал, что последние четыре года работал над игрой.\n\nОн начинал карьеру в российской Targem Games, потом переехал в Сербию и устроился в Ubisoft. Позже Дмитрий перешёл в Rockstar Games на должность <b>старшего сетевого программиста</b>.",
   ["🔥 - Респект", "🤔 - Не знал"],
   "👀 <b>A programmer from Yekaterinburg worked on GTA 6</b>\n\nDmitry Shamrikov said he had been working on the game for the past four years.\n\nHe started his career at the Russian studio Targem Games, then moved to Serbia and joined Ubisoft. Later, Dmitry joined Rockstar Games as a <b>senior network programmer</b>.",
   ["🔥 - Respect", "🤔 - Didn't know that"])),
 ("viceloot/140", P("😳 <b>Мифическое достижение на Xbox получили за 9 дней</b>\n\nИгрок II Dish II первым собрал <b>все достижения</b> GTA VI и получил Мифическую ачивку на Xbox. Для этого нужно:\n\n▫️ 100% сюжета\n▫️ 100 побочных миссий\n▫️ 39 операций в бандах\n▫️ 22 ограбления банков\n▫️ 50 мелких ограблений\n▫️ 100 ко*аиновых фламинго\n▫️ 300 трюков\n▫️ 90 бросков баскетбольного мяча\n\nИ ещё много других занятий.",
   ["🤯 - Вот это скорость", "🗿 - Он вообще спал?"],
   "😳 <b>Xbox's Mythic achievement unlocked in just 9 days</b>\n\nPlayer II Dish II was the first to get <b>every achievement</b> in GTA VI and earn the Mythic achievement on Xbox. It takes:\n\n▫️ 100% of the story\n▫️ 100 side missions\n▫️ 39 gang operations\n▫️ 22 bank robberies\n▫️ 50 small robberies\n▫️ 100 c*caine flamingos\n▫️ 300 stunts\n▫️ 90 basketball throws\n\nAnd lots of other activities.",
   ["🤯 - That's fast", "🗿 - Did he even sleep?"])),
 ("GTA6_6/1107", P("❓ <b>Перепрохождение миссий есть в коде игры</b>\n\nНо функция отключена.\n\nРазработчики сделали возможность перепроходить завершённые миссии, как в GTA V и RDR 2, но оставили её недоступной - вероятно, из-за глитчей, которыми пользовались игроки.",
   ["👍 - Пусть включат", "🤔 - Не особо нужно"],
   "❓ <b>Mission replay is in the game's code</b>\n\nBut the feature is turned off.\n\nThe developers made it possible to replay completed missions, like in GTA V and RDR 2, but kept it locked - probably because of glitches players were using.",
   ["👍 - Turn it on", "🤔 - Don't really need it"])),
 ("gta6news/3379", P("📸 <b>Общее фото актёров GTA 6</b>\n\nАктёры GTA 6 собрались на одном снимке, а рядом - персонажи, которых они сыграли.",
   ["🔥 - Узнал всех", "👀 - Ищу Лусию"],
   "📸 <b>A group photo of the GTA 6 cast</b>\n\nThe GTA 6 actors got together for one picture, next to the characters they play.",
   ["🔥 - I recognize everyone", "👀 - Looking for Lucia"])),
 ("viceloot/143", P("🤔 <b>На взломанной PS5 появилось мод-меню для GTA 6</b>\n\nЭнтузиасты сделали Leonida Mod Menu на основе утёкшей сборки игры. С ним можно:\n\n▫️ заменить Джейсона и Лусию почти любыми персонажами, даже животными\n▫️ управлять погодой и временем\n▫️ вызывать транспорт и телепортироваться\n▫️ устраивать цунами",
   ["🔥 - Хочу попробовать", "🤨 - Без читов интереснее"],
   "🤔 <b>A mod menu for GTA 6 shows up on a jailbroken PS5</b>\n\nFans made the Leonida Mod Menu based on a leaked build of the game. With it, you can:\n\n▫️ swap Jason and Lucia for almost any character, even animals\n▫️ control the weather and time\n▫️ spawn vehicles and teleport\n▫️ unleash a tsunami",
   ["🔥 - I want to try it", "🤨 - It's more fun without cheats"])),
 ("gta6news/3378", P("😁 <b>Сюжет GTA VI в двух словах</b>\n\nСлева - толстая книга «Сюжет GTA VI», справа - тоненькая: «Сюжет GTA VI, если бы Лусия не дружила с Кэт».",
   ["🤣 - Так и есть", "🗿 - Кэт не виновата"],
   "😁 <b>The GTA VI story in a nutshell</b>\n\nOn the left is a thick book, \"GTA VI Story.\" On the right is a thin one: \"GTA VI Story if Lucia wasn't friends with Kat.\"",
   ["🤣 - So true", "🗿 - It's not Kat's fault"])),
 ("GTA6_6/1116", P("😈 <b>Спидран «Психа»: как быстро поднять криминальный профиль</b>\n\nОсквернение могил засчитывается как тяжкое преступление. Если прокатиться на машине по кладбищу и посбивать надгробия, профиль быстро дойдёт до уровня <b>PSYCHO</b>.",
   ["😁 - Попробую", "🤨 - Жестковато"],
   "😈 <b>Psycho speedrun: how to raise your criminal profile fast</b>\n\nDesecrating graves counts as a serious crime. If you drive through a cemetery and knock over the headstones, your profile will quickly hit the <b>PSYCHO</b> level.",
   ["😁 - I'll try it", "🤨 - That's a bit much"])),
 ("GTA6_6/1113", P("😎 <b>Виньетку отключают через мод-меню на PS5</b>\n\nИгрокам надоело затемнение по краям экрана, и они убирают его с помощью мод-меню на взломанных PS5.",
   ["❤ - С виньеткой норм", "🔥 - Тоже бесит виньетка"],
   "😎 <b>Players turn off the vignette with a PS5 mod menu</b>\n\nPlayers got tired of the dark edges around the screen, so they're removing them with a mod menu on jailbroken PS5s.",
   ["❤ - The vignette is fine", "🔥 - The vignette bugs me too"])),
 ("gta6news/3380", P("🎬 <b>Актёры GTA 5 и GTA 6</b>\n\nСлева - актёры GTA 5 (2013), справа - актёры GTA 6 (2026).",
   ["🔥 - Обе команды топ", "🤔 - В пятёрке харизмы больше"],
   "🎬 <b>The GTA 5 and GTA 6 casts</b>\n\nOn the left is the GTA 5 cast (2013), and on the right is the GTA 6 cast (2026).",
   ["🔥 - Both casts are great", "🤔 - GTA 5 had more charisma"])),
 ("GTA6_6/1119", P("🫡 <b>Солида Снейка в Вайс-Сити заказывали?</b>\n\nGTA 6 - это все игры в одной: и стелс, и гонки, и рыбалка, и симс...",
   ["❤ - С модами на ПК будет ещё лучше", "🔥 - Жду не дождусь РП-проектов"],
   "🫡 <b>Did someone order Solid Snake in Vice City?</b>\n\nGTA 6 is every game in one: stealth, racing, fishing, even The Sims...",
   ["❤ - PC mods will make it even better", "🔥 - Can't wait for the RP servers"])),
 ("mir_gta6/1087", P("😁 <b>Налоговая добралась и до GTA VI</b>\n\nИгрок показал заблокированный счёт в игровом банке - больше <b>миллиона долларов</b>. В комментариях сразу спросили: «Заблокировали по 115-ФЗ?»",
   ["🤣 - Жиза", "😭 - Даже в игре не спрятаться"],
   "😁 <b>The tax office has made it to GTA VI</b>\n\nA player showed a blocked account in the in-game bank with over <b>a million dollars</b>. Someone in the comments immediately asked if it was frozen under Russia's anti-money-laundering law.",
   ["🤣 - Too real", "😭 - Can't hide even in a game"])),
 ("GTA6_6/1120", P("😊 <b>Самое быстрое ограбление в GTA 6</b>\n\nЗашёл, забрал деньги из кассы и ушёл - всё за пару секунд.",
   ["😁 - Чисто сработано", "👀 - А где копы?"],
   "😊 <b>The fastest robbery in GTA 6</b>\n\nWalk in, grab the cash from the register and walk out - all in a couple of seconds.",
   ["😁 - Clean job", "👀 - Where are the cops?"])),
 ("cybers/40672", P("🎮 <b>В GTA VI завезли Балерину Капучину</b>\n\nМоддинг GTA VI, обстановка: в игре появилась Балерина Капучина, которая летит на самолёте Бомбардиро Крокодило.\n\nПК-бояре, вы довольны?",
   ["🤣 - Довольны", "🤨 - Не зашло"],
   "🎮 <b>Ballerina Cappuccina has arrived in GTA VI</b>\n\nGTA VI modding, current situation: Ballerina Cappuccina is now in the game, flying on a Bombardiro Crocodilo plane.\n\nPC gamers, are you happy?",
   ["🤣 - Happy", "🤨 - Not for me"])),
 ("gta6news/3375", P("😁 <b>«Хайп по GTA 6 умер»</b>\n\nТем временем у всех друзей в списке - GTA VI.",
   ["🤣 - Ага, умер", "🗿 - Сам сейчас играю"],
   "😁 <b>\"The GTA 6 hype is dead\"</b>\n\nMeanwhile, every single friend on the list is playing GTA VI.",
   ["🤣 - Yeah, totally dead", "🗿 - I'm playing it right now"])),
 ("gta6news/3376", P("🎬 <b>Идеального перехода в GTA не существу-</b>\n\nПереход из катсцены в поездку на закате в GTA 6.",
   ["🔥 - Как в кино", "🤯 - Мурашки"],
   "🎬 <b>The perfect GTA transition doesn't exis-</b>\n\nA transition from a cutscene to a sunset drive in GTA 6.",
   ["🔥 - Just like a movie", "🤯 - Goosebumps"])),
 ("cybers/40683", P("🚗 <b>Где бесплатно забрать суперкары в GTA 6</b>\n\nВ сети собрали подборку мест, где можно бесплатно забрать суперкары и другие крутые машины. На каждой картинке - машина и её место на карте.\n\nЗабиваем в гараж и делимся с корешами.",
   ["🔥 - Тачки огонь", "👍 - Сохранил"],
   "🚗 <b>Where to get supercars for free in GTA 6</b>\n\nPeople online put together a list of spots where you can grab supercars and other cool rides for free. Each picture shows a car and its spot on the map.\n\nFill up your garage and share with your crew.",
   ["🔥 - These cars are fire", "👍 - Saved it"])),
]
start = datetime.datetime(2026, 12, 2, 8, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))
# уже были в канале (проверено по всем постам 1-173): программист, ачивка, перепрохождение, фото актёров, мод-меню, виньетка
SKIP = {"viceloot/138", "viceloot/140", "GTA6_6/1107", "gta6news/3379", "viceloot/143", "GTA6_6/1113"}
POSTS = [x for x in POSTS if x[0] not in SKIP]
out = []
for k, (src, text) in enumerate(POSTS):
    n = len(re.sub(r"<[^>]+>", "", text)); assert n <= 1024, (src, n)
    assert "—" not in text and "–" not in text, src
    out.append(dict(src=src, at=(start + datetime.timedelta(minutes=30 * k)).isoformat(), text=text))
    print(out[-1]["at"][11:16], src, n)
json.dump(out, open("sched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
