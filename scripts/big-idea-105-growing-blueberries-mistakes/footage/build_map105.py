"""Lập video-map 105 (bible garden-doc-v1 · luật 30/11: AI video là nguồn chính, chống lộ mặt).

python -X utf8 scripts/big-idea-105-growing-blueberries-mistakes/footage/build_map105.py
Câu mở `a` = nguyên văn trong ## TTS SCRIPT; mốc thật lấy ở render_plan105.py từ voice/voice.words.json.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "video-map.json"

HAND = ("an older man's weathered hands with a brown canvas chore-coat cuff, thick knuckles, a little soil on the fingertips")
HAND_A = "an older woman's hands with a cream cable-knit sweater cuff, short clean nails, one plain band ring"
SPEC = ("a highbush blueberry bush (Vaccinium corymbosum) with smooth-edged oval matte-green leaves about two inches long, "
        "slender reddish-brown twigs, and clusters of round dusty-blue berries, each with a small star-shaped crown at the tip")
SPEC_W = ("a bare dormant highbush blueberry bush (Vaccinium corymbosum) in winter with no leaves, slender reddish-brown young twigs "
          "and thicker gray canes with peeling bark")
SPEC_Y = ("the newest leaves of a highbush blueberry (Vaccinium corymbosum): smooth-edged oval leaves, bright yellow "
          "with clearly visible dark green veins")
YARD = "in a backyard garden bed edged with cedar boards and mulched with dark bark, a wooden fence and a few suburban garden trees softly blurred behind"
SUMMER = "warm natural summer light"
WINTER = "pale cold winter daylight, light frost on the mulch, a wooden fence softly blurred behind"
ONLY_HANDS = ("Tight framing: ONLY the hands and wrists are in frame — no head, no face, no body ever enters the shot; "
              "the camera never tilts up and never pulls back.")
NO_PEOPLE = "Still-life scene with NO person at all: no people, no hands, no face."
TAIL = " Natural color, true-to-life greens, soft lifted shadows, documentary realism, one slow simple motion, no text, no logo."
Y, SH, K = "SET_YARD", "SET_SHED", "SET_KITCHEN"
D, G = "GD-Day-Natural", "GD-Golden-Hour"

S, n = [], [0]


def sc(t, a, show, **kw):
    n[0] += 1
    d = {"id": f"105-{n[0]:02d}", "t": t, "a": a, "show": show}
    d.update(kw)
    S.append(d)


def ai(a, show, p, hands=False, topic="berries", **kw):
    body = (ONLY_HANDS + " " if hands else NO_PEOPLE + " ") + p + TAIL
    sc("V", a, show, p=body, topic=topic, set=kw.pop("set", Y), look=kw.pop("look", D),
       who=kw.pop("who", "T1 @TAY_B" if hands else "none"), **kw)


def card(a, show, c, claim="", **kw):
    hold = kw.pop("hold", {"table": 16, "timeline": 10, "vs": 9}.get(c["kind"], 6))
    sc("G", a, show, card=c, claim=claim, hold=hold, **kw)


# ── HOOK 0:00–0:39
ai("Is your blueberry bush giving you just a handful of small berries?", "bụi việt quất mùa hè chỉ có vài quả nhỏ xanh-lam thưa thớt",
   f"{SPEC} {YARD}, a sparse thin-branched bush with only about six small green-blue berries on the whole bush and mostly bare green leaves, no heavy berry clusters anywhere, {SUMMER}. 50mm lens, f/4, very slow push-in.",
   claim="-", lens="50 f/4", move="push", look=G, topic="berries")
card("Four mistakes can be behind that, folks,", "thẻ: 4 sai lầm, #1 = đất",
     {"kind": "notice", "title": "BLUEBERRIES: 4 MISTAKES", "big": "#1 SOIL", "small": "the other three: in a minute"}, claim="C01", hold=6)
ai("Picture the newest leaves from last summer.", "cận cảnh lá non vàng gân xanh ở ngọn cành, nắng hè",
   f"extreme close-up of {SPEC_Y}, at the tip of a branch, soft green leaves out of focus behind, {SUMMER}. 100mm macro lens, f/5.6, very slow push-in.",
   claim="C02", lens="100M f/5.6", move="push", look=G, topic="leaves")
ai("Yellow, with the veins still green?", "một lá vàng, gân xanh đậm rõ nét (giữ ≥3 s)",
   f"a single leaf of {SPEC_Y}, a vivid lemon-yellow leaf blade with a strongly contrasting network of dark emerald-green veins clearly visible across it, backlit by soft sun. 100mm macro lens, f/8, locked camera.",
   claim="C02", lens="100M f/8", move="lock", look=G, topic="leaves")
ai("That can mean the soil's pH is too high.", "tay bốc một nắm đất vườn sẫm trong lòng bàn tay cạnh gốc bụi",
   f"{HAND} holding a handful of dark garden soil in an open palm beside the base of a blueberry bush, {YARD}. 85mm lens, f/5.6, locked camera, the hand stays still.",
   hands=True, claim="C02", lens="85 f/5.6", move="lock", foley=["soil"], topic="soil")
card("Blueberries want it between four and a half and five and a half.", "thẻ: pH đích 4,5–5,5; trên 5,5 = quá cao",
     {"kind": "two", "items": [["GOAL", "pH 4.5–5.5"], ["TOO HIGH", "ABOVE 5.5"]]}, claim="C01", hold=6, num_ok=True)
ai("And garden compost and manure sit above seven,", "xe cút kít chất compost và phân chuồng sẫm ở góc vườn",
   f"a wheelbarrow of dark crumbly compost and aged manure beside a garden bed, a pitchfork leaning on it, {YARD}, {WINTER.replace('winter','overcast')}. 35mm lens, f/5.6, slow push-in.",
   claim="C03", lens="35 f/5.6", move="push", topic="soil")
ai("Then there are three more, and two of them", "bụi việt quất trụi lá mùa đông trong luống sân sau",
   f"{SPEC_W} {YARD}, {WINTER}. 50mm lens, f/4, locked camera, a faint breath of mist drifting.",
   claim="-", lens="50 f/4", move="lock", topic="prune")

# ── M1 · Lỗi 1: đất chưa đủ chua 0:39–3:38
ai("If your bush has dropped its leaves for winter,", "bụi việt quất trụi lá, cành đỏ nâu, sương giá",
   f"{SPEC_W} {YARD}, {WINTER}. 85mm lens, f/4, slow lateral slide.",
   claim="C02", lens="85 f/4", move="slide", topic="prune")
ai("Blueberries are picky eaters.", "chùm quả việt quất chín xanh-lam trên cành, sương sớm",
   f"a cluster of ripe dusty-blue blueberries with dew on a branch of {SPEC}, soft morning light. 100mm macro lens, f/5.6, slow push-in.",
   claim="C01", lens="100M f/5.6", move="push", look=G, topic="berries")
card("Now, the number shifts a little from state to state.", "bảng: pH khác nhau theo nguồn",
     {"kind": "table", "title": "pH TARGET BY SOURCE", "rows": [["4.5–5.5", "OSU · UMD"], ["4.5–5.0", "PENN STATE · UNH"]]},
     claim="C01 C12", hold=10, num_ok=True)
ai("Your lab report will tell you which end to aim for.", "tay xúc đất vào túi mẫu sạch không in chữ cạnh luống",
   f"{HAND} using a small garden trowel to scoop a sample of dark soil into a plain clear zip bag held open, beside a blueberry bed, {YARD}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C14", lens="50 f/4", move="lock", foley=["soil"], topic="soil")
ai("Here's what to do this month.", "tay đặt túi đất mẫu lên bàn gỗ ở nhà kho cạnh dụng cụ",
   f"{HAND} setting a small sealed plain sample bag of soil on an old wooden potting bench beside a trowel, in a garden shed, window light. 50mm lens, f/4, locked camera.",
   hands=True, claim="C14", lens="50 f/4", move="lock", set=SH, topic="soil")
card("It pays to test a full year before planting,", "thẻ: xét nghiệm đất trước khi trồng cả năm",
     {"kind": "notice", "title": "TEST FIRST", "big": "A FULL YEAR", "small": "before planting"}, claim="C14", hold=6, num_ok=True)
ai("Now for the part I promised.", "xẻng đất compost sẫm trên mặt luống",
   f"a shovel of dark compost resting on top of garden soil in a bed, {YARD}. 50mm lens, f/4, slow push-in.",
   claim="C03", lens="50 f/4", move="push", topic="soil")
ai("Dig them in, and you can push the pH past where a blueberry wants it.", "tay xới compost vào đất luống bằng bay",
   f"{HAND} working dark compost into the soil of a garden bed with a hand trowel, {YARD}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C04", lens="50 f/4", move="lock", foley=["soil"], topic="soil")
ai("Used coffee grounds?", "bã cà phê ướt trong phễu giấy trên bàn bếp gỗ",
   f"{HAND_A} holding a paper coffee filter of damp used coffee grounds over a ceramic bowl on a butcher-block kitchen counter, soft pale kitchen window daylight. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C06 C09", lens="85 f/5.6", move="lock", set=K, who="T1 @TAY_A", topic="soil")
card("Any change they make to the soil is temporary.", "thẻ: bã cà phê ≈ pH 6,5–6,8, đổi tạm thời",
     {"kind": "two", "items": [["COFFEE GROUNDS", "pH 6.5–6.8"], ["EFFECT", "TEMPORARY"]]}, claim="C06 C07 C09", hold=6, num_ok=True)
ai("Saving your coffee grounds for the bush?", "tay rắc bã cà phê quanh gốc bụi việt quất",
   f"{HAND} sprinkling used coffee grounds on the mulch around the base of {SPEC}, {YARD}, {SUMMER}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C05", lens="50 f/4", move="lock", topic="soil")
ai("Sulfur is the one that does the job, but it's slow.", "bao giấy kraft trơn không in chữ trên bàn nhà kho",
   f"a small plain kraft paper sack with no printing, folded closed, on an old wooden shed workbench beside a trowel and gloves, window light. 50mm lens, f/4, slow push-in.",
   claim="C11", lens="50 f/4", move="push", set=SH, topic="shed")
ai("It has to be worked into the soil before planting,", "tay trộn đều bột khoáng vàng nhạt vào đất luống trống",
   f"{HAND} mixing pale powder into the soil of an empty garden bed with a hand cultivator before any planting, {YARD}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C11 C13", lens="50 f/4", move="lock", foley=["soil"], topic="soil")
ai("Sprinkled on top after the plants are in,", "cận cảnh lớp bột nhạt nằm trên mặt đất, không ngấm",
   f"extreme close-up of a thin layer of pale powder sitting on top of dark mulched soil beside a blueberry plant, not mixed in. 100mm macro lens, f/8, locked camera.",
   claim="C10", lens="100M f/8", move="lock", topic="soil")
ai("If your bush is already planted,", "bụi việt quất trưởng thành trong luống phủ vỏ cây",
   f"{SPEC} {YARD}, mulched with dark bark, {SUMMER}. 50mm lens, f/4, locked camera, leaves moving slightly in a light breeze.",
   claim="C16", lens="50 f/4", move="lock", look=G, topic="berries")
card("So sulfur's a plan, not a Saturday job.", "thẻ dòng thời gian: test → trộn → chờ → trồng",
     {"kind": "timeline", "title": "SULFUR PLAN", "items": ["TEST|FIRST", "WORK IN|INTO SOIL", "WAIT|A YEAR OR MORE", "THEN|PLANT"],
      "at": [0, 0.1, 0.3, 0.52, 0.74]}, claim="C11 C13", hold=8)
ai("One safety note while we're on sulfur.", "kệ cao nhà kho, bao giấy đóng kín, tủ có chốt; không thấy thú cưng",
   f"a high shelf in a garden shed with a closed plain paper sack beside a latched wooden cabinet, tidy tools below, soft window light, no animals anywhere. 35mm lens, f/5.6, very slow push-in.",
   claim="C53", lens="35 f/5.6", move="push", set=SH, topic="shed")
card("Little kids can get into it too,", "thẻ: lưu huỳnh — xa thú cưng, trẻ nhỏ; Poison Control 1-800-222-1222",
     {"kind": "notice", "title": "SULFUR: PETS + KIDS", "big": "1-800-222-1222", "small": "POISON CONTROL · follow the label"}, claim="C53 C54 C55", hold=12, num_ok=True)
ai("There's a bit of history that fits.", "vùng đất cát Pine Barrens, thông và bụi việt quất dại thấp, sương",
   "a sandy acidic pine barrens landscape in morning mist, scattered pitch pines and low wild blueberry shrubs among sandy soil, wide natural light. 35mm lens, f/5.6, very slow push-in.",
   claim="C56", lens="35 f/5.6", move="push", topic="history", set=Y)
ai("More than a century ago,", "hàng bụi việt quất dại thấp trên đất cát",
   "rows of low wild blueberry shrubs on pale sandy acidic soil in soft morning light, no people. 50mm lens, f/4, slow lateral slide.",
   claim="C56", lens="50 f/4", move="slide", topic="history")
ai("According to one history,", "đất sẫm giàu phân và vệt bột vôi trắng rắc trên mặt",
   "rich dark soil heavily mixed with manure and a white chalky lime dusting on the surface, a single wild blueberry seedling struggling in it. 85mm lens, f/5.6, locked camera.",
   claim="C57", lens="85 f/5.6", move="lock", topic="history")
ai("The bush wasn't the problem.", "một bụi việt quất dại khoẻ trên đất cát chua",
   "a single healthy wild blueberry bush thriving in pale sandy acidic soil, soft morning light. 85mm lens, f/4, slow push-in.",
   claim="C57", lens="85 f/4", move="push", topic="history")
card("So that's mistake one.", "thẻ: sai lầm #1 = pH đất",
     {"kind": "notice", "title": "MISTAKE #1", "big": "SOIL pH", "small": "test first · sulfur takes time"}, claim="C01 C13", hold=6)
ai("But a healthy bush can still give you small berries,", "bụi khoẻ, lá xanh bóng nhưng ít quả nhỏ",
   f"{SPEC} with glossy healthy leaves but only a few small berries on it, {YARD}, {SUMMER}. 50mm lens, f/4, very slow push-in.",
   claim="-", lens="50 f/4", move="push", look=G, topic="berries")

# ── M2 · Lỗi 2: một bụi 3:38–6:04
ai("Quick question before we go on.", "luống việt quất sân sau, ánh sáng dịu",
   f"a backyard garden bed with a single blueberry bush, {YARD}, soft overcast light. 35mm lens, f/5.6, slow push-in.",
   claim="-", lens="35 f/5.6", move="push", topic="pair")
ai("Here's why I ask.", "bụi việt quất nở rộ hoa trắng hình chuông tháng 5",
   f"a blueberry bush covered in white urn-shaped blossoms in May, {YARD}, soft spring light. 85mm lens, f/4, very slow push-in.",
   claim="-", lens="85 f/4", move="push", topic="pair")
ai("By July, you're counting a handful of small berries.", "cành tháng 7 chỉ có vài quả nhỏ xanh-lam",
   f"close view of a July branch of {SPEC} with only a handful of small green-blue berries, {SUMMER}. 85mm lens, f/5.6, locked camera.",
   claim="-", lens="85 f/5.6", move="lock", look=G, topic="berries")
ai("Most highbush types can make fruit on their own.", "ong đậu trên hoa việt quất trắng, cận cảnh",
   "a honeybee on a white urn-shaped blueberry blossom, macro, pollen visible, soft spring light, shallow depth of field. 100mm macro lens, f/4, locked camera.",
   claim="C19", lens="100M f/4", move="lock", topic="pair")
ai("That's the missing piece.", "hai bụi việt quất khác giống cạnh nhau, quả xanh-lam to trĩu cành",
   f"two different highbush blueberry bushes planted close together, branches heavy with large plump ripe blue berries, {YARD}, warm golden-hour light. 50mm lens, f/4, slow push-in.",
   claim="C17 C18", lens="50 f/4", move="push", look=G, topic="pair")
ai("And berry size has always been the prize.", "tay nâng rổ gỗ nhỏ đựng quả việt quất to mọng",
   f"{HAND} holding a small wooden basket of large plump blueberries, a plain wooden table, soft window light. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C58", lens="85 f/5.6", move="lock", topic="berries")
ai("A little over a hundred years ago,", "thùng gỗ cổ điển đựng quả việt quất lớn, một đồng xu cent cạnh quả",
   "a rustic wooden crate of very large blueberries on a farmhouse table with one US one-cent coin beside a berry for scale, soft window light. 85mm lens, f/5.6, slow push-in.",
   claim="C58", lens="85 f/5.6", move="push", set=K, topic="history")
ai("She wanted big berries.", "cận cảnh quả việt quất to trong bát sứ",
   "extreme close-up of large plump blueberries in a white ceramic bowl, soft window light. 100mm macro lens, f/5.6, slow slide.",
   claim="C58", lens="100M f/5.6", move="slide", topic="berries")
ai("It starts with a second plant sitting close to the first,", "hai cây việt quất non trồng cạnh nhau, ong bay giữa",
   f"two young blueberry plants planted close together in a mulched bed, a bee drifting between them, {YARD}, {SUMMER}. 50mm lens, f/4, locked camera.",
   claim="C20", lens="50 f/4", move="lock", topic="pair")
card("Picture two yards side by side.", "thẻ so sánh: một bụi · hai giống khác nhau",
     {"kind": "vs", "left": "ONE BUSH", "right": "TWO DIFFERENT KINDS", "mid": "VS"}, claim="C17 C18 C21 C22", hold=10)
ai("That pair makes the bigger berries,", "cận cảnh chùm quả to chín sớm màu xanh-lam sẫm",
   f"a macro of a large ripe dusty-blue berry cluster on a branch of {SPEC}, golden light. 100mm macro lens, f/5.6, slow push-in.",
   claim="C17 C18 C21 C22", lens="100M f/5.6", move="push", look=G, topic="berries")
ai("Don't keep all your eggs in one basket, folks.", "tay kéo thước dây giữa hai cây non cách nhau vài feet",
   f"{HAND} pulling a measuring tape between two young blueberry plants in a bed, about three to four feet apart, {YARD}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C20", lens="50 f/4", move="lock", topic="pair")
card("December's for choosing your pair.", "dòng thời gian: tháng 12 chọn cặp · đất cần lưu huỳnh thì chờ",
     {"kind": "timeline", "title": "YOUR PAIR", "items": ["DECEMBER|PICK A PAIR", "NEEDS SULFUR|WAIT A YEAR+", "IN RANGE|PLANT"],
      "at": [0, 0.15, 0.4, 0.7]}, hold=12)
card("And there's a catch worth knowing.", "thẻ: miền Nam — rabbiteye chỉ thụ phấn với rabbiteye",
     {"kind": "notice", "title": "IN THE SOUTH", "big": "RABBITEYE + RABBITEYE", "small": "a pair must match"}, claim="C23", hold=8)
ai("So pick two kinds that can pollinate each other.", "tay cầm hai chậu cây việt quất non cạnh nhau trên ghế gỗ, thẻ cây để trắng",
   f"{HAND} holding two small potted blueberry plants side by side on a wooden bench at a garden nursery, blank plain plant tags, no text. 50mm lens, f/4, locked camera.",
   hands=True, claim="C23", lens="50 f/4", move="lock", topic="pair")
ai("Two bushes and healthy soil.", "hai bụi khoẻ cạnh nhau trong luống phủ vỏ cây",
   f"two healthy highbush blueberry bushes side by side in a mulched bed, {YARD}, {SUMMER}. 50mm lens, f/4, slow push-in.",
   claim="C17", lens="50 f/4", move="push", look=G, topic="pair")
ai("Now look at the oldest wood on your bush,", "cận cảnh cành già xám dày bong vỏ ở gốc bụi",
   f"close-up of a thick gray cane with peeling bark at the base of {SPEC_W}, {WINTER}. 100mm macro lens, f/5.6, slow push-in.",
   claim="C31", lens="100M f/5.6", move="push", topic="prune")

# ── M3 · Lỗi 3: cành già 6:04–8:36
ai("Here's the thing about pruning.", "bụi việt quất rậm xám trụi lá mùa đông, cành dày chen chúc",
   f"a dense overgrown {SPEC_W} with many thick gray canes crowded together, {YARD}, {WINTER}. 50mm lens, f/4, very slow push-in.",
   claim="C31", lens="50 f/4", move="push", topic="prune")
ai("Let's start with the old wood.", "tay gạt cành tìm phần thấp gần mặt đất",
   f"{HAND} gently parting the twigs low on a dormant blueberry bush to show the thick canes near the ground, {WINTER}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C31", lens="50 f/4", move="lock", topic="prune")
ai("Gray, thick, bark peeling off in strips.", "cận cảnh vỏ xám bong từng dải trên cành già (giữ ≥3 s)",
   "extreme close-up of gray thick blueberry cane bark peeling off in strips, shallow depth of field, cold daylight. 100mm macro lens, f/8, locked camera.",
   claim="C31", lens="100M f/8", move="lock", topic="prune")
ai("That's old wood, and an old cane gives small fruit", "một cành già xám cạnh cành non đỏ nâu, đặt song song",
   f"on a weathered wooden workbench, one thick gray peeling blueberry cane lying beside one slender reddish-brown young twig, cold window light. 85mm lens, f/5.6, slow slide.",
   claim="C25", lens="85 f/5.6", move="slide", set=SH, topic="prune")
card("Cut any cane that's older than six years,", "thẻ: cắt cành già hơn 6 năm; vài nơi bắt đầu từ 5",
     {"kind": "vs", "left": "OLDER THAN 6 YEARS", "right": "SOME START AT 5", "mid": "CUT"}, claim="C28 C31", hold=8, num_ok=True)
ai("Cut them right down at the ground,", "tay cắt một cành xám sát gốc bằng kéo cắt cành lớn",
   f"{HAND} wearing no gloves, using long-handled loppers to cut a thick gray cane flush at the ground of a dormant blueberry bush, {WINTER}. 50mm lens, f/4, locked camera, slow motion.",
   hands=True, claim="C31", lens="50 f/4", move="lock", topic="prune")
card("Here's a safe limit.", "thẻ: tối đa khoảng 1/5 số cành mỗi năm",
     {"kind": "notice", "title": "PER YEAR", "big": "ABOUT 1/5", "small": "of the canes, no more"}, claim="C33", hold=5.5, num_ok=True)
ai("A bush that's been left alone for years", "bụi bỏ bê lâu năm rậm rạp trong sân mùa đông",
   f"a long-neglected tangled {SPEC_W} {YARD}, {WINTER}. 35mm lens, f/5.6, slow push-in.",
   claim="C37", lens="35 f/5.6", move="push", topic="prune")
ai("Now, when.", "bụi ngủ đông phủ sương giá lúc rạng đông",
   f"{SPEC_W} {YARD}, frost on every twig at dawn, soft cold light. 85mm lens, f/4, locked camera, a faint breath of mist.",
   claim="C36", lens="85 f/4", move="lock", topic="prune")
card("Depending on where you live,", "dòng thời gian: tháng 12 lên kế hoạch · tháng 1–3 tỉa · xuân lá và hoa",
     {"kind": "timeline", "title": "PRUNING CALENDAR", "items": ["DECEMBER|PLAN", "JANUARY–MARCH|PRUNE", "SPRING|NEW GROWTH"], "at": [0, 0.15, 0.4, 0.7]}, hold=6.5)
ai("December's for planning.", "tay mài lưỡi kéo cắt cành trên đá mài ở bàn nhà kho",
   f"{HAND} sharpening the blade of hand pruners on a whetstone at a wooden shed workbench, window light. 50mm lens, f/4, locked camera.",
   hands=True, claim="-", lens="50 f/4", move="lock", set=SH, topic="shed")
ai("Think of it like cleaning out a closet.", "bụi đã tỉa gọn, thoáng giữa, cành xám dày đã bỏ",
   f"a freshly pruned {SPEC_W} with an open center and the thick gray canes removed, clean cuts, {YARD}, {WINTER}. 50mm lens, f/4, slow push-in.",
   claim="C34", lens="50 f/4", move="push", topic="prune")
ai("Pruning also keeps the crop load in check,", "chùm quả to mọng, đều trên cành",
   f"a macro of a large plump cluster of ripe blueberries on a branch of {SPEC}, golden light. 100mm macro lens, f/5.6, locked camera.",
   claim="C30", lens="100M f/5.6", move="lock", look=G, topic="berries")
ai("Picture yourself out there on a mild March morning,", "tay cầm kéo cắt cành cán dài làm việc quanh bụi buổi sáng nhẹ",
   f"{HAND} holding long-handled loppers while working around a dormant blueberry bush on a mild late-winter morning, {YARD}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C26 C27", lens="50 f/4", move="lock", topic="prune")
ai("That's the whole job.", "cốc men hơi nước trên cọc hàng rào gỗ trước bụi đã tỉa",
   f"a steaming enamel mug resting on a wooden fence post in front of a neatly pruned blueberry bush, early morning soft light. 50mm lens, f/4, slow push-in.",
   claim="-", lens="50 f/4", move="push", topic="prune")
ai("Got a young bush, under three years old?", "cây việt quất non cao ~1 foot, cành mảnh trong lớp phủ vỏ cây",
   f"a small young blueberry plant about a foot tall with thin spindly twigs in a mulched bed, {YARD}, {SUMMER}. 50mm lens, f/4, slow push-in.",
   claim="C32", lens="50 f/4", move="push", look=G, topic="berries")
ai("And here's the hard one.", "tay bấm bỏ nụ hoa nhỏ trên cây non, cận cảnh",
   f"extreme close-up of {HAND} pinching off a small flower bud from a young blueberry plant, macro. 100mm macro lens, f/5.6, locked camera.",
   hands=True, claim="C35 C38", lens="100M f/5.6", move="lock", topic="berries")
ai("But the bush puts that energy into roots and new growth instead,", "cây non nảy chồi mới đỏ-xanh khoẻ",
   f"a young blueberry plant pushing fresh new shoots in spring, {YARD}, soft morning light. 85mm lens, f/4, slow push-in.",
   claim="C35", lens="85 f/4", move="push", topic="berries")
ai("That's three.", "luống phủ vỏ cây buổi chiều tháng 7, nắng gắt, bóng ngắn",
   f"{YARD}, a mulched bed with a blueberry bush on a hot July afternoon, harsh high sun, short shadows, slight heat shimmer. 50mm lens, f/5.6, locked camera.",
   claim="C47", lens="50 f/5.6", move="lock", look=G, topic="roots")

# ── M4 · Lỗi 4: rễ nông & bón sai 8:36–10:37
ai("Blueberry roots are shallow and thin as hair.", "tay nâng bầu rễ việt quất: rễ mảnh như tóc, nông",
   f"{HAND} holding a blueberry root ball lifted from a pot, showing fine shallow hair-thin roots in dark soil, {YARD}. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C47", lens="85 f/5.6", move="lock", foley=["soil"], topic="roots")
ai("Picture a hot July afternoon, three o'clock,", "lá việt quất rũ dưới nắng gắt buổi chiều",
   f"the drooping leaves of {SPEC} in harsh afternoon sun, {YARD}. 85mm lens, f/4, locked camera.",
   claim="C47 C48", lens="85 f/4", move="lock", topic="roots")
ai("So keep the soil moist.", "tay tưới chậm quanh gốc bằng bình tưới mạ kẽm",
   f"{HAND} slowly watering the soil at the base of a blueberry bush with a galvanized watering can, {YARD}, {SUMMER}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C45 C46", lens="50 f/4", move="lock", foley=["pour"], topic="roots")
card("In a dry spell, don't let it go more than seven to ten days", "thẻ: ~1 inch nước/tuần; khô hạn tưới sâu mỗi 7–10 ngày",
     {"kind": "notice", "title": "WATER", "big": "ABOUT 1 INCH / WEEK", "small": "dry spell: a good soak every 7–10 days"}, claim="C45 C46 C60", hold=5.5, num_ok=True)
ai("Then tuck the ground in with mulch, like a blanket.", "tay rải vỏ cây phủ gốc bụi, lớp dày đều",
   f"{HAND} spreading dark bark mulch in an even layer around the base of a blueberry bush, about three to four inches deep, {YARD}. 50mm lens, f/4, locked camera.",
   hands=True, claim="C50", lens="50 f/4", move="lock", topic="roots")
ai("Now, what I promised.", "bao phân trơn không in chữ trên bàn nhà kho",
   "a plain unprinted white fertilizer sack on an old wooden shed bench, window light. 50mm lens, f/4, slow push-in.",
   claim="C39", lens="50 f/4", move="push", set=SH, topic="shed")
card("Blueberries use the ammonium form of nitrogen.", "thẻ so sánh: ammonium ✅ · nitrate ❌ (cây không dùng được)",
     {"kind": "vs", "left": "AMMONIUM", "right": "NITRATE", "mid": "CAN'T USE"}, claim="C39 C40", hold=10)
ai("And many all-purpose garden fertilizers are mostly nitrate.", "tay đổ hạt phân trắng ra lòng bàn tay từ bao trơn",
   f"{HAND} tipping a few small white fertilizer granules from a plain unprinted sack into an open palm, a shed bench behind. 85mm lens, f/5.6, locked camera.",
   hands=True, claim="C41", lens="85 f/5.6", move="lock", set=SH, topic="shed")
ai("Check the label, skip the high-nitrate ones,", "tay cầm bao phân, mặt nhãn quay đi, để dưới tay vịn xa tầm với",
   f"{HAND} lifting a plain unprinted fertilizer sack from a shed floor onto a high wooden shelf, label side facing away, no animals in the shot. 50mm lens, f/4, locked camera.",
   hands=True, claim="C39 C42", lens="50 f/4", move="lock", set=SH, topic="shed")
ai("And go easy, especially on young plants.", "cây việt quất non trong luống phủ vỏ cây",
   f"a young blueberry plant in a mulched bed, {YARD}, {SUMMER}. 50mm lens, f/4, locked camera.",
   claim="C44", lens="50 f/4", move="lock", look=G, topic="roots")
card("Scatter it in a ring twelve to eighteen inches", "thẻ: vòng phân cách gốc 12–18 inch, không sát thân",
     {"kind": "notice", "title": "FERTILIZER RING", "big": "12–18 IN OUT", "small": "not against the stem"}, claim="C43", hold=6, num_ok=True)
ai("Follow the rate on the bag,", "hạt phân rắc nhẹ trên lớp phủ cách gốc, cận cảnh",
   f"a few white fertilizer granules scattered on dark bark mulch a good distance from the stem of a blueberry plant, macro. 100mm macro lens, f/5.6, locked camera.",
   claim="C44", lens="100M f/5.6", move="lock", topic="roots")
card("Your bush will tell you which of the four it's got,", "bảng tự soi 4 lỗi",
     {"kind": "table", "title": "WHAT YOUR BUSH IS TELLING YOU",
      "rows": [["YELLOW + GREEN VEINS", "SOIL pH"], ["BLOOMS, SMALL BERRIES", "ONE BUSH"], ["GRAY OLD CANES", "PRUNE"], ["WILTING IN JULY", "ROOTS + FOOD"]]},
     claim="C02 C17 C25 C47", hold=11.5)

# ── KẾT
ai("You're the kind of gardener who looks before you pour.", "bụi việt quất phủ vỏ cây trong ánh vàng hoàng hôn, yên bình",
   f"{SPEC} {YARD}, warm golden-hour evening light, peaceful, one slow push-in. 50mm lens, f/4.",
   claim="-", lens="50 f/4", move="push", look=G, topic="berries")
card("Test the soil.", "thẻ: test · trồng đối tác · tỉa cành già",
     {"kind": "timeline", "title": "THE THREE", "items": ["TEST|THE SOIL", "PLANT|A PARTNER", "PRUNE|THE OLD"], "at": [0, 0.15, 0.35, 0.55]}, hold=6)

M = {
    "video": "big-idea-105-growing-blueberries-mistakes", "script": "script.md", "wpm": 154.0, "bible": "garden-doc-v1", "look": D,
    "topics": {}, "topic_fallback": {
        "berries": ["pair", "leaves"], "leaves": ["berries", "soil"], "soil": ["leaves", "shed"], "pair": ["berries"],
        "prune": ["berries", "roots"], "roots": ["berries", "prune"], "history": ["soil", "berries"], "shed": ["soil", "prune"]},
    "topic_last": ["berries", "soil", "prune", "pair"],
    "style": ("Photorealistic American home-garden documentary. Highbush blueberry (Vaccinium corymbosum): smooth-edged oval matte-green leaves, "
              "slender reddish-brown twigs, round dusty-blue berries with a small star-shaped crown. Midwest/Northeast suburban backyard garden "
              "bed edged with cedar boards and dark bark mulch, wooden fence. When hands appear: an older man's weathered hands with a brown canvas "
              "chore-coat cuff, thick knuckles, a little soil on the fingertips (kitchen scenes: an older woman's hands in a cream cable-knit cuff). "
              "Full-frame cinema camera look, natural color science, true-to-life greens, soft lifted shadows, slow steady camera."),
    "negative": ("text, captions, letters, numbers, watermark, logo, brand labels, readable labels, faces, heads, reflections of faces, full body, "
                 "blackberry thorns, raspberry canes, grapes, holly, huckleberry, red autumn leaves on summer scenes, oversaturated neon green, "
                 "teal and orange grade, fisheye, shallow f/1.4 blur, extra fingers, deformed hands, time-lapse growth, fast motion, animals, pets"),
    "rules": {"max_uses_per_clip": 4, "no_repeat": True, "ai_only_if_stock_missing": False, "ai_label_on_screen": False,
              "real_fallback": "V (video AI) — user chốt 30/11/2026: stock thật chỉ phụ hoạ",
              "voice": "Quentin ElevenLabs, voice/voice.words.json (154,0 wpm)"},
    "scenes": S,
}
for s in S:
    if s["t"] == "V":
        M["topics"].setdefault(s["topic"], []).append(s["id"])
OUT.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "cảnh ·", sum(s["t"] == "V" for s in S), "AI ·", sum(s["t"] == "G" for s in S), "thẻ")
