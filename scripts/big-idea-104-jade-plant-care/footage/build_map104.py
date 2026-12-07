"""Lập video-map 104 (bible garden-doc-v1 · luật 30/11: AI video là nguồn chính, chống lộ mặt).

python -X utf8 scripts/big-idea-104-jade-plant-care/footage/build_map104.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "video-map.json"
HAND = "an older woman's hands with a cream cable-knit sweater cuff, short clean nails, one plain band ring"
SPEC = ("a jade plant (Crassula ovata) with thick, fleshy, glossy oval leaves in opposite pairs on sturdy woody stems, "
        "true jade-green leaves with a faint red edge")
KIT = "on a white-painted farmhouse kitchen windowsill in winter, soft daylight, snow softly blurred outside the glass"
ONLY_HANDS = ("Tight framing: ONLY the hands and wrists are in frame — no head, no face, no body ever enters the shot; "
              "the camera never tilts up and never pulls back.")
NO_PEOPLE = "Still-life scene with NO person at all: no people, no hands, no face."
TAIL = " Natural color, true-to-life greens, soft lifted shadows, documentary realism, one slow simple motion, no text, no logo."
K, H, D = "SET_KITCHEN", "GD-Holiday-Interior", "GD-Day-Natural"

S, n = [], [0]


def sc(t, a, show, **kw):
    n[0] += 1
    d = {"id": f"104-{n[0]:02d}", "t": t, "a": a, "show": show}
    d.update(kw)
    d.setdefault("amb", "kitchen_winter")
    S.append(d)


def ai(a, show, p, hands=False, topic="jade", **kw):
    body = (ONLY_HANDS + " " if hands else NO_PEOPLE + " ") + p + TAIL
    sc("V", a, show, p=body, topic=topic, set=kw.pop("set", K), look=kw.pop("look", D),
       who=kw.pop("who", "T1 @TAY_A" if hands else "none"), **kw)


def card(a, show, c, claim="", **kw):
    hold = kw.pop("hold", {"table": 16, "timeline": 10}.get(c["kind"], 6))
    sc("G", a, show, card=c, claim=claim, hold=hold, **kw)


# ── HOOK 0:00–0:45
ai("Leaves dropping off your jade plant this winter?", "lá jade mọng rụng trên bậu cửa sổ mùa đông, cây jade chậu đất nung phía sau",
   f"a few plump fallen jade leaves lying on a windowsill in front of {SPEC} in a terracotta pot, {KIT}. 50mm lens, f/4, very slow push-in.",
   claim="C01", lens="50 f/4", move="push", look=H)
ai("Those fat little leaves on the sill", "cận cảnh 3 lá jade mọng nằm trên bậu sơn trắng, sương giá ngoài kính",
   "extreme close-up of three plump, fleshy, oval fallen jade (Crassula ovata) leaves lying on a white-painted windowsill, frost patterns on the window glass behind. 100mm macro lens, f/8, slow lateral slide.",
   claim="-", lens="100M f/8", move="slide")
ai("A resting jade barely drinks in winter,", "bình tưới đồng rót vào chậu jade, nước đọng trên mặt đất",
   f"{HAND} tilting a small copper watering can and pouring water into the soil of {SPEC} in a terracotta pot, water pooling on the soil surface, {KIT}. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C01 C03", lens="85 f/5.6", move="lock", foley=["pour"], topic="water")
card("That's mistake number one of three.", "thẻ 3 sai lầm: #1 nước · ánh sáng · kính lạnh",
     {"kind": "notice", "title": "3 WINTER CARE MISTAKES", "big": "#1 WATER", "small": "then light · then cold glass"}, claim="C01")
ai("The other two wear a jade down in other ways:", "jade vươn dài, thân trơ, ngả về cửa sổ trong góc tối",
   f"a leggy jade plant (Crassula ovata) with long thin bare stems and widely spaced pale leaves, leaning toward a window in a dim corner of a farmhouse room in winter, gray light. 35mm lens, f/5.6, slow push-in.",
   claim="C15 C16", lens="35 f/5.6", move="push", topic="light")
ai("Your jade's already telling you how you're watering it,", "bàn tay cầm 2 lá jade rụng cạnh nhau (một mọng, một nhăn)",
   f"{HAND} holding two fallen jade (Crassula ovata) leaves side by side in an open palm — one plump, swollen and glossy, the other thin and wrinkled — {KIT}. 100mm macro lens, f/8, locked camera, the hand stays still.",
   hands=True, claim="C08 C09", lens="100M f/8", move="lock", topic="leaves")
ai("So let's start with the watering can.", "tay đặt bình tưới xuống bàn gỗ cạnh chậu jade",
   f"{HAND} setting a small copper watering can down on a butcher-block counter beside {SPEC} in a terracotta pot, winter window light. 50mm lens, f/4, locked camera.",
   hands=True, claim="-", lens="50 f/4", move="lock", topic="water")
ai("Before you pour another drop, push a finger two inches into the soil.", "ngón tay cắm sâu vào đất chậu jade (2 inch)",
   f"extreme close-up of {HAND.replace('hands', 'hand')} pushing one index finger straight down into the dry potting soil of a terracotta pot holding {SPEC}, up to the second knuckle. 100mm macro lens, f/8, locked camera, slow motion.",
   hands=True, claim="C12", text="2 INCHES", lens="100M f/8", move="lock", foley=["soil"], topic="water")

# ── M1 · tưới như mùa hè 0:45–3:45
ai("If it's still damp down there,", "tay đặt bình tưới trở lại kệ",
   f"{HAND} placing a small copper watering can back on a wooden kitchen shelf, a jade plant softly blurred below. 50mm lens, f/4, locked camera.",
   hands=True, claim="C12", lens="50 f/4", move="lock", topic="water")
ai("If it's dry, go ahead and water it,", "tưới chậm quanh gốc rồi nhấc bình đi",
   f"{HAND} slowly watering the soil at the base of {SPEC} in a terracotta pot, then lifting the watering can away. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C04 C06", lens="85 f/5.6", move="lock", foley=["pour"], topic="water")
ai("Why's this such a big deal in winter?", "jade trên bậu cửa sổ, nắng đông thấp, tuyết ngoài kính",
   f"{SPEC} in a terracotta pot {KIT}, low winter sun, long soft shadows. 50mm lens, f/4, very slow push-in.",
   claim="C03", lens="50 f/4", move="push", look=H)
ai("The days are short, the light's weak,", "ánh đông nhạt quét qua lá jade, bóng dài",
   f"pale weak winter afternoon light sliding slowly across the thick leaves of {SPEC}, long shadows on the sill, snow outside. 85mm lens, f/5.6, locked camera.",
   claim="C03", lens="85 f/5.6", move="lock")
ai("Pour in the same water you gave it back in July,", "đất sẫm ướt sũng, nước đọng ở đĩa lót chậu",
   "close-up of dark, soggy, waterlogged potting soil in a terracotta pot with water standing in the saucer underneath, the thick base stem of a jade plant (Crassula ovata) rising from it, dim winter light. 100mm macro lens, f/8, very slow push-in.",
   claim="C01 C38", lens="100M f/8", move="push", topic="water")
card("The roots start to rot,", "thẻ: đất ướt + rễ đang nghỉ → thối → rụng lá",
     {"kind": "notice", "title": "WET SOIL + RESTING ROOTS", "big": "ROT", "small": "and the leaves let go"}, claim="C01 C38")
ai("Don't swing too far the other way, though.", "đất khô nứt co khỏi thành chậu, lá jade gầy nhăn",
   "close-up of bone-dry cracked potting soil pulling away from the inner edge of a terracotta pot, a jade plant (Crassula ovata) above it with thin, wrinkled, shriveled leaves. 50mm lens, f/5.6, slow lateral slide.",
   claim="C02 C07", lens="50 f/5.6", move="slide", topic="leaves")
ai("Now, about those leaves I promised you could read.", "tay nhặt một lá jade rụng trên bậu",
   f"{HAND} picking up one fallen fleshy jade leaf from a white-painted windowsill, {KIT}. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="-", lens="85 f/5.6", move="lock", topic="leaves")
ai("If it's soft and squishy,", "ngón tay bóp nhẹ lá jade mọng, nhũn, trong như ngấm nước",
   f"extreme close-up of {HAND.replace('hands', 'fingers')} gently squeezing a swollen, soft, slightly translucent, waterlogged fallen jade (Crassula ovata) leaf. 100mm macro lens, f/8, locked camera, slow gentle motion.",
   hands=True, claim="C08", lens="100M f/8", move="lock", topic="leaves")
ai("If it's wrinkled and shriveled,", "ngón tay cầm lá jade nhăn teo như nho khô",
   f"extreme close-up of {HAND.replace('hands', 'fingers')} holding a thin, wrinkled, shriveled jade (Crassula ovata) leaf, deep wrinkles like a raisin. 100mm macro lens, f/8, locked camera.",
   hands=True, claim="C09", lens="100M f/8", move="lock", topic="leaves")
card("Both kinds can drop.", "thẻ 2 cột: nhũn = thừa nước · nhăn = thiếu nước",
     {"kind": "two", "items": [["SQUISHY", "TOO WET"], ["WRINKLED", "TOO DRY"]]}, claim="C08 C09 C10")
ai("So don't just see a fallen leaf and reach for the can.", "tay ngừng trên bình tưới rồi rụt lại",
   f"{HAND} reaching toward a small copper watering can on a kitchen counter, pausing, then pulling back and resting on the counter, a jade plant beside it. 50mm lens, f/4, locked camera.",
   hands=True, claim="C11", lens="50 f/4", move="lock", topic="water")
ai("A jade forgives a little thirst", "jade khoẻ, đất mặt khô, bình yên",
   f"{SPEC} in a terracotta pot with dry soil on the surface, healthy and upright, {KIT}. 50mm lens, f/4, slow orbit.",
   claim="C11", lens="50 f/4", move="orbit")
card("So how often should you water?", "bảng bất đồng: khoảng 1 lần/tháng (UC ANR) · để đất khô (UW · Clemson · Penn State) · không khô kiệt (UConn)",
     {"kind": "table", "title": "HOW OFTEN IN WINTER?", "rows": [["ABOUT 1×/MONTH", "UC ANR blog · California"], ["LET SOIL DRY", "UW · Clemson · Penn State"], ["NOT BONE-DRY", "UConn"]]},
     claim="C04 C05 C06 C07", hold=22)
card("Put that together, and it's plain as day.", "thẻ: đất là đồng hồ · lịch chỉ là lời nhắc",
     {"kind": "notice", "title": "THE RULE", "big": "SOIL = CLOCK", "small": "the calendar is just a reminder"}, claim="C04 C05")
ai("But that finger two inches down makes the call.", "nhìn từ trên: ngón tay trong đất chậu jade",
   f"overhead top-down view of {HAND.replace('hands', 'hand')} with one finger pushed into the soil of a terracotta pot holding {SPEC}. 50mm lens, f/5.6, locked camera.",
   hands=True, claim="C12", lens="top 50 f/5.6", move="lock", topic="water")
ai("A clay pot dries out faster than plastic,", "chậu đất nung đặt cạnh chậu nhựa, jade trong chậu đất nung",
   f"{SPEC} in an unglazed terracotta clay pot standing next to an empty plain plastic pot on a butcher-block counter, soft window light. 50mm lens, f/4, slow lateral slide.",
   claim="C36", lens="50 f/4", move="slide", topic="pots")
ai("And put the plant food away.", "tay đặt chai phân bón (không nhãn) lên kệ cao",
   f"{HAND} placing a plain unlabeled bottle of liquid plant food up on a high wooden kitchen shelf. 35mm lens, f/5.6, locked camera.",
   hands=True, claim="C33", lens="35 f/5.6", move="lock", topic="pots")
ai("Now, a quick question for you before we go on.", "jade trên bậu cửa sổ, nắng dịch chuyển (câu hỏi: cửa sổ hướng nào?)",
   f"{SPEC} on a sunny windowsill, sunlight patches slowly moving across the sill, {KIT}. 35mm lens, f/5.6, slow push-in.",
   claim="-", text="WHICH WINDOW?", lens="35 f/5.6", move="push", topic="light")
ai("Because here's the thing.", "cửa sổ nắng nhất nhà, jade sát kính ban ngày",
   f"{SPEC} sitting close to a bright sunny south-facing window in a farmhouse kitchen, winter sunshine, snow outside. 50mm lens, f/4, very slow push-in.",
   claim="-", lens="50 f/4", move="push", topic="light", look=H)

# ── M2 · chỗ quá tối 3:45–6:23
ai("Mistake two is the spot itself.", "jade vươn dài, lóng thưa, ngả về cửa sổ",
   "a leggy jade plant (Crassula ovata) with long skinny stems, lots of bare stem between widely spaced leaves, the whole plant leaning toward a window across a dim room. 35mm lens, f/5.6, slow lateral slide.",
   claim="C15", lens="35 f/5.6", move="slide", topic="light")
ai("The leaves can turn a paler green, too.", "cận lá jade xanh nhạt, thưa",
   "close-up of pale, washed-out light-green jade (Crassula ovata) leaves spaced far apart on a thin stem, dim indoor light. 100mm macro lens, f/8, very slow push-in.",
   claim="C16", lens="100M f/8", move="push", topic="light")
card("How much does it want?", "thẻ 2 cột: 4+ giờ nắng trực tiếp · 6+ giờ sáng mạnh",
     {"kind": "vs", "left": "4+ HRS DIRECT SUN", "right": "6+ HRS BRIGHT LIGHT", "mid": "OR"}, claim="C13 C17", hold=10)
ai("Either way, the answer in a December house comes out the same.", "tay bê chậu jade tới cửa sổ hướng Nam đầy nắng",
   f"{HAND} carrying {SPEC} in a terracotta pot and setting it down near a bright sunny south-facing window, winter sun pouring in. 50mm lens, f/4, locked camera.",
   hands=True, claim="C14", lens="50 f/4", move="lock", topic="light")
ai("A north window usually won't give it enough.", "cửa sổ hướng Bắc ánh xám, jade xỉn",
   "a jade plant (Crassula ovata) on a dim north-facing windowsill under flat gray winter light, dull colors, overcast sky outside. 35mm lens, f/5.6, locked camera.",
   claim="C13 C14", lens="35 f/5.6", move="lock", topic="light")
ai("Now, a word if you've got pets.", "mèo mướp nằm phơi nắng trên bậu cửa (không có cây trên bậu)",
   "a tabby cat lying in a patch of winter sunshine on a wide farmhouse windowsill, no plants on the sill, relaxed and still. 50mm lens, f/4, locked camera, only the cat's tail moves slowly.",
   claim="C35", lens="50 f/4", move="lock", topic="pets")
card("The ASPCA lists jade as toxic", "thẻ ASPCA: độc với chó, mèo, ngựa · nghi ăn phải → gọi bác sĩ thú y",
     {"kind": "notice", "title": "ASPCA", "big": "TOXIC TO DOGS, CATS & HORSES", "small": "ate some? call your vet or ASPCA Poison Control"},
     claim="C34 C35", hold=12)
ai("So pick a sunny spot your pets can't get to.", "tay đặt chậu jade lên kệ cao đầy nắng",
   f"{HAND} lifting {SPEC} in a terracotta pot onto a high sunny wooden plant shelf above a kitchen counter. 50mm lens, f/4, locked camera.",
   hands=True, claim="C35", lens="50 f/4", move="lock", topic="pets")
ai("Here's something that can give you a scare.", "cận mép lá jade đỏ ửng trong nắng",
   "extreme close-up of thick jade (Crassula ovata) leaves with healthy green centers and thin bright red edges, glowing in sunlight. 100mm macro lens, f/8, slow lateral slide.",
   claim="C18", lens="100M f/8", move="slide", topic="jade")
ai("A little blush on the edges", "jade khoẻ, viền đỏ nhẹ, trong nắng cửa sổ",
   f"{SPEC} with a soft red blush on the leaf edges, standing in bright window sun, {KIT}. 50mm lens, f/4, slow orbit.",
   claim="C18", lens="50 f/4", move="orbit", topic="jade")
ai("And if that jade came from your mother's kitchen,", "cây jade già thân gỗ to trong chậu đất cũ ở bếp",
   "an old, large jade plant (Crassula ovata) with a thick gnarled woody trunk and many branches in a weathered old clay pot on a farmhouse kitchen floor beside a window. 35mm lens, f/5.6, very slow push-in.",
   claim="C43", lens="35 f/5.6", move="push", topic="jade", look=H)
ai("One thing not to do right now, though.", "tay đẩy cây kéo tỉa (đang đóng) sang bên cạnh chậu jade",
   f"{HAND} sliding a closed pair of pruning shears aside on a butcher-block counter next to a leggy jade plant. 50mm lens, f/4, locked camera.",
   hands=True, claim="C41", lens="50 f/4", move="lock", foley=["scissors_table"], topic="jade")
ai("And here's something to keep in mind about that same sunny window.", "jade bên cửa sổ nắng (gợi ý ra hoa)",
   f"{SPEC} in warm winter window light, a few tiny buds at the branch tips, {KIT}. 85mm lens, f/5.6, slow push-in.",
   claim="C29", lens="85 f/5.6", move="push", topic="bloom", look=H)
ai("It can even help a grown jade bloom now and then.", "chùm hoa sao trắng-hồng nhỏ trên jade (minh hoạ)",
   "extreme close-up of small clusters of tiny white-and-pink star-shaped flowers at the branch tips of a mature jade plant (Crassula ovata), thick fleshy leaves around them, soft winter light. 100mm macro lens, f/8, very slow push-in.",
   claim="C28 C29", lens="100M f/8", move="push", topic="bloom", note="hoa = minh hoạ (C28 hiếm nở trong nhà)")
ai("But only if you get one thing right at night.", "cửa sổ lúc chạng vạng tối dần, jade thành bóng",
   "a jade plant (Crassula ovata) silhouetted against a farmhouse window as winter dusk fades to night, the room slowly darkening. 50mm lens, f/4, locked camera.",
   claim="C25", lens="50 f/4", move="lock", topic="night", look=H)

# ── M3 · kính lạnh & gió lùa 6:23–8:39
ai("Mistake three.", "cửa sổ ban đêm, sương giá bám ngoài kính, jade sát kính",
   "night: frost crystals slowly forming on the outside of a dark window pane, a jade plant (Crassula ovata) sitting close to the cold glass inside, dim moonlight. 85mm lens, f/5.6, locked camera.",
   claim="C21", lens="85 f/5.6", move="lock", topic="night", amb="kitchen_winter")
ai("Picture a clear January night.", "đêm tháng 1 trăng sáng, nhà yên, vài lá jade áp vào kính",
   "a clear moonlit January night seen from inside a quiet dark farmhouse kitchen, frost creeping across the outside of the window, a jade plant with a couple of its leaves resting flat against the cold glass. 35mm lens, f/5.6, very slow push-in.",
   claim="C21", lens="35 f/5.6", move="push", topic="night", look=H)
card("Here's what a jade likes.", "thẻ 2 cột: ngày 65–75°F · đêm 50–55°F",
     {"kind": "two", "items": [["DAY", "65–75°F"], ["NIGHT", "50–55°F"]]}, claim="C19 C20", hold=10)
ai("So don't let the leaves touch the windowpane in winter.", "tay kéo chậu jade lùi vài inch khỏi kính ban đêm",
   f"{HAND} sliding a terracotta pot holding {SPEC} back a short way from a frosty window at night, warm lamp glow in the room. 50mm lens, f/4, locked camera.",
   hands=True, claim="C21 C23", lens="50 f/4", move="lock", topic="night")
ai("Watch out for drafts, too.", "rèm lay động vì gió lùa qua khe cửa sổ cũ, jade gần đó",
   "a sheer curtain fluttering from a cold draft coming through a gap in an old wooden window frame, a jade plant on a nearby table, winter evening. 50mm lens, f/4, locked camera.",
   claim="C22", lens="50 f/4", move="lock", topic="night")
card("Now, remember that bloom I mentioned?", "thẻ: nụ thích đêm mát ~55°F, không phải kính lạnh",
     {"kind": "notice", "title": "BUDS LIKE", "big": "COOL NIGHTS ~55°F", "small": "a cool room — not cold glass"}, claim="C24 C30")
card("And here's why all this matters so much.", "thẻ zone: ngoài trời quanh năm chỉ zone 11–12",
     {"kind": "notice", "title": "OUTDOORS YEAR-ROUND", "big": "ZONES 11–12", "small": "everywhere else: indoors for winter"}, claim="C31 C42")
ai("So that windowsill is its whole world till spring.", "jade trên bậu cửa sổ, tuyết rơi ngoài kính",
   f"{SPEC} on a windowsill while snow falls gently outside the glass, quiet winter afternoon. 50mm lens, f/4, locked camera.",
   claim="C42", lens="50 f/4", move="lock", topic="jade", look=H)
ai("Two quick pot notes while it's sitting there.", "jade to nặng ngọn trong chậu đất nung nặng trên sàn",
   "a big top-heavy jade plant (Crassula ovata) with a thick trunk in a heavy wide terracotta pot standing on a wooden floor by a window. 35mm lens, f/5.6, slow orbit.",
   claim="C37", lens="35 f/5.6", move="orbit", topic="pots")
ai("But don't do it now.", "tay đẩy chậu to rỗng và bao đất (đóng) sang một bên",
   f"{HAND} pushing an empty larger terracotta pot and a closed plain unlabeled bag of potting mix aside on a potting bench. 50mm lens, f/4, locked camera.",
   hands=True, claim="C32", lens="50 f/4", move="lock", topic="pots", text="SPRING")

# ── M4 · ra hoa đông + thẻ triệu chứng 8:39–10:32
ai("So let's get back to those flowers.", "phòng mát lúc chạng vạng, jade, bình tưới để sang bên",
   "a jade plant (Crassula ovata) in a cool, quiet room at dusk, a watering can set aside on the shelf, soft fading light. 50mm lens, f/4, slow push-in.",
   claim="C24", lens="50 f/4", move="push", topic="bloom", look=H)
card("Here's the recipe.", "thẻ công thức: thu ít nước · đêm ~55°F · tối không đèn · rồi tưới khi đất khô",
     {"kind": "timeline", "title": "BLOOM RECIPE", "items": ["FALL|LESS WATER", "NIGHTS|~55°F", "AFTER DARK|NO LAMPS", "THEN|WATER WHEN DRY"], "at": [0, 0.1, 0.3, 0.52, 0.74]},
     claim="C24 C26", hold=14)
ai("And here's the one thing you've got to get right at night.", "tay tắt đèn bàn, jade chìm vào bóng tối",
   f"{HAND} switching off a small table lamp beside a jade plant at night, the room going dark. 50mm lens, f/4, locked camera.",
   hands=True, claim="C25 C27", lens="50 f/4", move="lock", topic="night")
ai("Break it up with even a little light,", "đèn hiên hắt qua kính lên cây jade ban đêm",
   "night: a porch light outside shining through the window glass and lighting up a jade plant (Crassula ovata) on the sill inside the dark room. 50mm lens, f/4, locked camera.",
   claim="C25 C27", lens="50 f/4", move="lock", topic="night")
ai("Now, fair warning.", "jade trưởng thành có vài chùm hoa sao (minh hoạ)",
   "a mature jade plant (Crassula ovata) with a few small clusters of white star-shaped flowers among thick fleshy leaves, on a windowsill in soft winter light. 50mm lens, f/4, slow orbit.",
   claim="C28 C29", lens="50 f/4", move="orbit", topic="bloom", note="hoa = minh hoạ (C28)")
ai("If it doesn't, you've still got a healthy jade,", "jade khoẻ, không hoa, bậu cửa sáng",
   f"{SPEC}, healthy and full with no flowers, on a bright windowsill, {KIT}. 50mm lens, f/4, very slow push-in.",
   claim="-", lens="50 f/4", move="push", topic="jade")
card("So let's put the whole winter on one card.", "bảng 4 triệu chứng (Editorial Signature)",
     {"kind": "table", "title": "WINTER SYMPTOM CARD", "rows": [["SQUISHY", "TOO WET"], ["WRINKLED", "TOO DRY"], ["STRETCHED & PALE", "TOO DARK"], ["LEAVES ON GLASS", "MOVE IT BACK"]]},
     claim="C08 C09 C15 C16 C21 C23", hold=17)
ai("Going easy is the tried and true way", "jade bên cửa sổ tuyết, yên bình",
   f"{SPEC} in a terracotta pot by a frosty window, calm winter afternoon, snow outside. 35mm lens, f/5.6, slow lateral slide.",
   claim="-", lens="35 f/5.6", move="slide", topic="jade", look=H)
ai("So tonight, before that watering can comes out,", "ngón tay cắm vào đất (gọi lại mẹo)",
   f"{HAND.replace('hands', 'hand')} pushing one finger into the soil of a terracotta pot holding {SPEC}, a copper watering can waiting beside it. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C12", lens="85 f/5.6", move="lock", topic="water")
ai("You're the kind of gardener", "jade khoẻ trong nắng sớm, đẩy máy chậm (kết)",
   f"{SPEC} glowing in early morning winter sunlight on a windowsill, frost melting on the glass. 50mm lens, f/4, very slow push-in.",
   claim="-", lens="50 f/4", move="push", topic="jade", look=H)

TOPICS = {}
for d in S:
    if d["t"] != "G":
        TOPICS.setdefault(d["topic"], []).append(d["id"])
m = {
    "topics": TOPICS,
    "topic_fallback": {"water": ["leaves", "jade"], "leaves": ["water", "jade"], "light": ["jade"], "pets": ["jade", "light"],
                       "bloom": ["jade", "night"], "night": ["jade", "light"], "pots": ["jade", "water"], "jade": ["light", "pots", "water"]},
    "topic_last": ["jade", "light", "pots", "water"],
    "video": "big-idea-104-jade-plant-care",
    "script": "script.md",
    "wpm": 154.5,
    "bible": "garden-doc-v1",
    "look": D,
    "style": ("Photorealistic American home-garden documentary. " + SPEC[0].upper() + SPEC[1:] +
              ". Midwest farmhouse kitchen in winter: butcher-block counter, white-painted windowsill, terracotta pots. When hands appear: " +
              HAND + ". Full-frame cinema camera look, natural color science, true-to-life greens, soft lifted shadows, slow steady camera."),
    "negative": ("text, captions, letters, numbers, watermark, logo, brand labels, readable labels, faces, heads, reflections of faces, full body, "
                 "Portulacaria afra, dwarf jade, peperomia, cactus spines, succulent rosette, echeveria, oversaturated neon green, teal and orange grade, "
                 "fisheye, shallow f/1.4 blur, extra fingers, deformed hands, time-lapse growth, fast motion"),
    "rules": {"max_uses_per_clip": 4, "no_repeat": True, "ai_only_if_stock_missing": False, "ai_label_on_screen": False,
              "real_fallback": "V (video AI) — user chốt 30/11/2026: stock thật chỉ phụ hoạ",
              "voice": "Quentin ElevenLabs, voice/voice.words.json (154,5 wpm)",
              "loop_b_note": "loop B 174,7 s (3:33 → 6:28): không chèn khoảng câm / hiệu ứng kéo dài trong đoạn này"},
    "scenes": S,
}
json.dump(m, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "scenes ·", sum(d["t"] == "V" for d in S), "AI ·", sum(d["t"] == "G" for d in S), "thẻ")
