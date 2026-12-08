# 08.12: посты на 14–15.12 (по 8 в день). Источники сверены со всеми постами канала 1–316 и отложкой 08–13.12.
from autopost import SIGN
q = lambda p: "<blockquote>" + "\n".join(p) + "</blockquote>"
P = lambda ru, rp, en, ep: f"{ru}\n\n{q(rp)}\n\n🇺🇸 {en}\n\n{q(ep)}\n\n{SIGN}"
POSTS = [
 # ── 14.12 ──
 ("viceloot/180", P("💀 <b>В GTA 6 нашли постаревших Джейсона и Лусию</b>\n\nВ файлах игры обнаружили модели главных героев в старости. Возможно, Rockstar использует их в DLC, действие которого развернётся через несколько лет после основной истории.",
   ["🔥 - Жду такое DLC", "🤔 - Просто заготовка"],
   "💀 <b>Aged Jason and Lucia found in GTA 6</b>\n\nModels of the main characters in old age were found in the game files. Rockstar may use them in a DLC set several years after the main story.",
   ["🔥 - I want that DLC", "🤔 - Just unused assets"])),
 ("GTA6_6/1155", P("⚡️ <b>В GTA 6 вас может убить молния</b>\n\nЭто может случиться в любой момент, причём шторм для этого не нужен: хватает обычной облачной погоды.",
   ["😱 - Теперь боюсь туч", "😂 - Реализм на максимум"],
   "⚡️ <b>Lightning can kill you in GTA 6</b>\n\nIt can happen at any moment, and you don't even need a storm: regular cloudy weather is enough.",
   ["😱 - Now I'm scared of clouds", "😂 - Maximum realism"])),
 ("gta6deluxe/2658", P("🚔 <b>Как мгновенно сбросить розыск после ограбления банка</b>\n\n▫️ Перед ограблением зайдите в магазин одежды, пригрозите продавцу и наденьте любой бесплатный наряд\n▫️ Быстро езжайте к банку, не попадаясь полиции на глаза до начала ограбления\n▫️ Забрав деньги, скройтесь из поля зрения NPC и снимите украденную одежду\n\nПереодеваться в машине и долго уходить от полиции не придётся.",
   ["😎 - Возьму на заметку", "🤔 - Это же баг"],
   "🚔 <b>How to instantly lose your wanted level after a bank robbery</b>\n\n▫️ Before the robbery, go to a clothing store, threaten the clerk and put on any free outfit\n▫️ Hurry to the bank without being seen by the police before the robbery starts\n▫️ Once you have the money, get out of the NPCs' sight and take off the stolen clothes\n\nNo need to change clothes in the car or spend ages escaping the police.",
   ["😎 - Good to know", "🤔 - That's a bug"])),
 ("gta6deluxe/2664", P("🐦 <b>В GTA 6 есть голубь, который крашит игру</b>\n\nИгроки нашли над одной из вышек голубя, который просто висит в воздухе. Если его ранить, например выстрелом или лопастью вертолёта, игра сразу вылетает с ошибкой. Пока непонятно, баг это или шутка разработчиков.",
   ["🤣 - Голубь-босс", "🐛 - Обычный баг"],
   "🐦 <b>GTA 6 has a pigeon that crashes the game</b>\n\nPlayers found a pigeon simply hanging in the air above one of the towers. If you hurt it, for example by shooting it or hitting it with a helicopter blade, the game instantly crashes with an error. It's still unclear whether it's a bug or a joke by the developers.",
   ["🤣 - A boss pigeon", "🐛 - Just a bug"])),
 ("viceloot/174", P("📈 <b>Успех GTA 6 вернул интерес к старым играм Rockstar</b>\n\nНа ПК заметно вырос онлайн:\n▫️ GTA V Enhanced - на 71%\n▫️ Red Dead Redemption 2 - на 102%\n▫️ GTA V Legacy - на 35%\n\nНа мобильных загрузки игр серии GTA выросли втрое, а ежедневная аудитория - на 88%.",
   ["🤠 - Пошёл в RDR 2", "🌴 - Играю только в шестую"],
   "📈 <b>The success of GTA 6 has revived interest in older Rockstar games</b>\n\nPlayer counts on PC have grown noticeably:\n▫️ GTA V Enhanced - up 71%\n▫️ Red Dead Redemption 2 - up 102%\n▫️ GTA V Legacy - up 35%\n\nOn mobile, downloads of GTA games have tripled, and daily players are up 88%.",
   ["🤠 - Off to play RDR 2", "🌴 - I only play the sixth one"])),
 ("GTA6_6/1164", P("💄 <b>Неудачный макияж может изуродовать лицо Лусии</b>\n\nИгрок обнаружил, что некоторые варианты макияжа дают ужасный результат. В конце видео громкий звук, убавьте громкость.",
   ["😱 - Это кошмар", "😂 - Лусия, прости"],
   "💄 <b>Bad makeup can ruin Lucia's face</b>\n\nA player found that some makeup options give horrible results. There's a loud sound at the end of the video, so turn the volume down.",
   ["😱 - That's a nightmare", "😂 - Sorry, Lucia"])),
 ("viceloot/173", P("⚰️ <b>Для фанатов GTA 6 выпустили гроб</b>\n\nКорпус покрашен в фиолетовый глянец, есть розовая неоновая подсветка, а на крышке - «звезда розыска» из страз.",
   ["😂 - Хоронить только так", "😬 - Это перебор"],
   "⚰️ <b>A coffin has been made for GTA 6 fans</b>\n\nIt's painted glossy purple, has pink neon lighting, and the lid features a rhinestone \"wanted star\".",
   ["😂 - The only way to go", "😬 - That's too much"])),
 ("gta6news/3411", P("🚗 <b>Джейсона случайно похитили</b>\n\nДжейсон разбился на мотоцикле и упал прямо в багажник машины NPC, как раз когда у кабриолета закрывалась крыша.",
   ["🤣 - Вот это поворот", "🤯 - В этой игре возможно всё"],
   "🚗 <b>Jason gets accidentally kidnapped</b>\n\nJason crashed his motorcycle and fell right into an NPC's car trunk just as the convertible's roof was closing.",
   ["🤣 - What a twist", "🤯 - Anything is possible in this game"])),
 # ── 15.12 ──
 ("GTA6_6/1157", P("🏃 <b>Джейсон умеет делать суперглайд из Apex Legends</b>\n\nВ Apex этот приём работает так: подкат и прыжок нажимаются одновременно, когда герой залезает на препятствие. Если поймать правильный тайминг, вас запустит вперёд на большой скорости.",
   ["😎 - Пойду тренироваться", "🤔 - Зачем это в GTA"],
   "🏃 <b>Jason can do the Apex Legends superglide</b>\n\nIn Apex, this trick works by pressing slide and jump at the same time while climbing over an obstacle. If you get the timing right, you'll be launched forward at high speed.",
   ["😎 - Off to practice", "🤔 - Why is this in GTA"])),
 ("gta6news/3414", P("😡 <b>Rockstar объяснила, почему NPC в GTA 6 так быстро злятся</b>\n\n«Мы хотели воссоздать смешную версию нашего мира, где все быстро злятся», - сказал Роб Нельсон.\n\nЕщё из интервью:\n▫️ Мемы про 67 не добавили, чтобы игра не устарела через полгода\n▫️ Без переноса релиза вырезали бы сюжетную линию Cellerica\n▫️ В игре 1563 здания с интерьерами и 33 тысячи уникальных NPC",
   ["🤣 - NPC как в жизни", "😤 - Бесят их психи"],
   "😡 <b>Rockstar explained why GTA 6 NPCs get angry so quickly</b>\n\n\"We wanted to recreate a funny version of our world, where everyone is quick to anger,\" Rob Nelson said.\n\nMore from the interview:\n▫️ There are no 67 memes, so the game won't feel dated in six months\n▫️ Without the delay, the Cellerica storyline would've been cut\n▫️ The game has 1,563 enterable buildings and 33K unique NPCs",
   ["🤣 - NPCs just like in real life", "😤 - Their tantrums annoy me"])),
 ("GTA6_6/1163", P("📻 <b>Радио Circoloco Broadcast передаёт тайное послание</b>\n\nЕсли очистить звук и оставить только голос, в стихах звучит подсказка:\n▫️ Исследовать Грассриверс ночью\n▫️ Лучше с включённым радио в машине, чтобы ловить места с помехами\n▫️ Двигаться по краю карты\n▫️ Искать кучу дорожных знаков и горящий дом\n\nПасхалку ещё не разгадали. Если знаете больше, пишите в комментариях.",
   ["🕵️ - Иду искать", "👀 - Жду разгадку"],
   "📻 <b>Circoloco Broadcast radio is sending a secret message</b>\n\nIf you clean up the audio and leave only the voice, it gives a hint in verse:\n▫️ Explore Grassrivers at night\n▫️ Preferably with the car radio on, to find spots with interference\n▫️ Move along the edge of the map\n▫️ Look for a pile of road signs and a burning house\n\nThe Easter egg hasn't been solved yet. If you know more, share it in the comments.",
   ["🕵️ - Going to look", "👀 - Waiting for the answer"])),
 ("viceloot/175", P("🐅 <b>Тигр против аллигатора</b>\n\nИгрок поймал тигра и отвёз его на болота, чтобы устроить схватку с аллигатором. Бой действительно состоялся, хоть и недолгий.",
   ["🐅 - Ставлю на тигра", "🐊 - Аллигатор сильнее"],
   "🐅 <b>A tiger vs. an alligator</b>\n\nA player caught a tiger and took it to the swamps to make it fight an alligator. The fight really happened, though it didn't last long.",
   ["🐅 - My money's on the tiger", "🐊 - The alligator is stronger"])),
 ("gta6deluxe/2681", P("🌀 <b>Как открыть сильнейшие ураганы в GTA 6</b>

Нужно пройти 2 побочные миссии в укреплённом комплексе Фредди на севере округа Леонард, у озера.

▫️ Обойдите мины и дроны, доберитесь до двери бункера. Через 2-7 игровых дней придёт СМС
▫️ Вернитесь с оружием и пройдите экскурсию по бункеру с Фредди

Уйдёте от Фредди - сразу попадёте в ураган. Потом ураганы иногда будут случаться в свободной игре.",
   ["🌪 - Хочу ураган", "😨 - Лучше без него"],
   "🌀 <b>How to unlock the strongest hurricanes in GTA 6</b>

You need to finish 2 side missions at Freddie's fortified compound north of Leonard County, by the lake.

▫️ Avoid mines and drones and reach the bunker door. A text arrives in 2-7 in-game days
▫️ Come back armed and take Freddie's bunker tour

Leave Freddie and you're caught in a hurricane. After that, hurricanes sometimes appear in free roam.",
   ["🌪 - I want a hurricane", "😨 - Better without it"])),
 ("GTA6_6/1166", P("⛽️ <b>Бензин кончается только у игрока</b>\n\nИгрок простоял у заправки целый игровой день и выяснил, что NPC не заправляются.",
   ["🤨 - Нечестно", "🤷 - Мелочь"],
   "⛽️ <b>Only the player runs out of gas</b>\n\nA player stood at a gas station for a whole in-game day and found out that NPCs never refuel.",
   ["🤨 - That's unfair", "🤷 - No big deal"])),
 ("gta6news/3421", P("🚐 <b>Самый простой способ уйти от полиции после ограбления</b>\n\nДостаточно спрятаться в кузове припаркованного фургона.",
   ["😎 - Гениально", "🤣 - Полиция слепая"],
   "🚐 <b>The easiest way to lose the cops after a robbery</b>\n\nJust hide in the back of a parked van.",
   ["😎 - Genius", "🤣 - The police are blind"])),
 ("mir_gta6/1137", P("🕹 <b>GTA 2 переделывают в 3D</b>\n\nЭнтузиаст делает мод, который заменяет вид сверху на полноценную 3D-камеру. Уже можно ездить на машинах, гулять по городу и стрелять, но многие объекты из оригинала пока остались плоскими.",
   ["🔥 - Хочу поиграть", "👴 - Лучше оригинал"],
   "🕹 <b>GTA 2 is being remade in 3D</b>\n\nA fan is making a mod that replaces the top-down view with a full 3D camera. You can already drive cars, walk around the city and shoot, but many objects from the original are still flat.",
   ["🔥 - I want to play it", "👴 - The original is better"])),
]
