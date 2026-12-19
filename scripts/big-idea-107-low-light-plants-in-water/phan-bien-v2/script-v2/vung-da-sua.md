# Vùng đã sửa sau Phản biện Vòng 1 — big-idea-107 (13/12/2026)

> Phiên bản trước đã nhận 4 CHẶN + 6 NÊN SỬA từ Script Critic V1 và 3 CHẶN + 3 NÊN SỬA từ Packaging Critic R3.
> Orchestrator đã áp dụng sửa toàn bộ các mục CHẶN & NÊN SỬA (giữ nguyên Title A cho đến khi user chốt đề xuất R3 ở GATE [3]) và đã qua **7/7 cổng máy `gate.py` (0 FAIL, 0 WARNING)**.
> Dưới đây là các vùng đã sửa (kèm ngữ cảnh 1 câu liền kề). Bản đầy đủ có mã `[C..]` nằm tại `script.md` trong cùng thư mục.

---

### Vùng 1 — Header & Thumbnail (L3, L29, R3)
- **Before (Thumb):** `7 SHADE PLANTS / CLEAN WATER · 7 DAYS` (split bình gốm/hổ phách)
- **After (Thumb):**
  - **PA1 (Khuyên render trước — R3):** `CLOUDY JAR?` / `CLEAN WHITE ROOTS` (Before→After ❌/✅: trái lọ nước đục có lá ngập khoanh đỏ + mũi tên, phải bình nước trong đã tuốt sạch lá ngập, rễ trắng khỏe cạnh cửa sổ sáng dịu, faceless, ghép chữ Pillow L29)
  - **PA2 (Test & Compare):** `ROTTING ROOTS?` / `CLEAN JAR FIX` + huy hiệu số `7`
  - **Title hiện tại (đã duyệt GATE [1]):** `7 Low-Light Plants in Water (No Soil, No Smell, No Bugs)`
  - **Title đề xuất R3 (trình user chọn ở GATE [3]):** `7 Low Light Indoor Plants in Water (No Soil, No Bugs)`
  - Cập nhật `LOOP` 1 thành `pitch-dark room with zero light works for water plants .. Now for that free window check` và `CITE_ZONE` 3–4 khớp lời mới.

### Vùng 2 — Mở đầu Hook & P02 (0:00–1:05 · Sửa R3 CHẶN #1, #2; R1 CHẶN #4; R3 NÊN SỬA #11; R1 GỢI Ý)
- **Before (P01):**
  "Put a plant in a glass jar in a dim room, and two weeks later it's cloudy, sour, and drawing bugs? That's not bad luck, folks. In warm water, mosquitoes can go from egg to adult in one week or less [C01], and stale water breeds rot bacteria [C03]. So here's your first move tonight. Strip every leaf below the waterline [C05], then dump and scrub that jar every seven days [C02, C06]. That breaks the bug cycle and keeps oxygen fresh, plain and simple [C01, C03]. Now, you'll hear people promise zero sunlight works for water plants — it doesn't [C10]. Right ahead, I'll show you the quick window check that tells you if your dim room actually makes the cut."
- **After (P01):**
  "Want seven low-light indoor plants in water with no soil, without the cloudy jars, sour smell, or indoor bugs? That's not out of reach, folks [C08]. In warm water, mosquitoes can go from egg to adult in one week or less [C01], and stale water breeds rot bacteria [C03]. So here's your first move tonight. Strip every leaf below the waterline [C05], then dump and scrub that jar twice a week while cuttings root — or whenever it turns cloudy — and every seven days once roots settle [C02, C04, C06]. That breaks the bug cycle and keeps oxygen fresh, plain and simple [C01, C03]. Now, you'll hear people promise a pitch-dark room with zero light works for water plants — it doesn't [C10]. Right ahead, we'll walk through the quick window check that tells you if your dim room actually makes the cut."
- **Before (P02):**
  "First, let's compare two jars in the same apartment. Jar one's clear glass, topped off whenever it drops, and swapped every two or three weeks. Jar two's shaded — ceramic, tinted glass, or a jar wrapped in craft paper — dumped and scrubbed clean as a whistle once a week [C02, C06]. Same plant, night-and-day difference."
- **After (P02):**
  "First, let's compare two jars in the same apartment. Jar one's got leaves sitting below the waterline, topped off whenever it drops, and swapped every two or three weeks [C05, C17]. Jar two's stripped clean, scrubbed twice a week while it's rooting, and washed clean as a whistle every week once roots settle [C02, C04, C05, C06]. Same cutting, night-and-day difference."

### Vùng 3 — P03 & P04 (Cơ chế muỗi + tảo · Sửa R1 NÊN SỬA `"they'll hatch"`)
- **Before (P03):**
  "Drop a leaf under the waterline, and it'll decay even faster [C05]. ... In warm indoor water, they'll hatch into flying adults in seven days or less [C01, C02]. ... You've gotta wipe those glass walls with warm water and a little elbow grease once a week [C02, C06]."
- **After (P03):**
  "Leave a leaf under the waterline, and it'll decay even faster [C05]. ... In warm indoor water, that cycle's quick — eggs can grow into flying adults in seven days or less [C01, C02]. ... You've gotta wipe those glass walls with warm water and a little elbow grease each week [C02, C06]."
- **P04 (context + nhẹ từ):**
  "What about green algae? Algae need light hitting the water. Keep your jar out of direct sun [C14, C19], or slip a clear jar inside a ceramic mug so the leaves get light while the roots stay shaded. Want extra backup? A small chunk of horticultural charcoal at the bottom helps keep water fresher between swaps [C07]." *(đúng Lưu ý kiểm định #1 của research-brief: không gán tên trường vào mẹo che ánh sáng bình)*

### Vùng 4 — P06 & P08 (M1 Window Check + Pet Warning · Sửa R1 CHẶN #5 & GỢI Ý)
- **Before (P06):**
  "Here's the honest part. Very few plants hang on below fifty foot-candles, so a dark closet won't work [C10]. Low light indoors is twenty-five to one hundred foot-candles [C08]."
- **After (P06):**
  "Here's the honest part. Low light indoors runs twenty-five to one hundred foot-candles, and since very few plants hang on below fifty, a dark closet won't cut it [C08, C10]."
- **Before (P08):** "That's dead wrong."
- **After (P08):** "That's just plain wrong."

### Vùng 5 — P09, P10, P11 (M2 Chinese Evergreen & Lucky Bamboo · Sửa R1 CHẶN #3, #6 & NÊN SỬA #9)
- **Before (P09):**
  "Let's start with the three toughest long-haulers — plants that'll stay happy in water for a year or longer when you keep that jar clean."
- **After (P09):**
  "Let's start with three tough low-light picks — two that'll hold up in water for a year or longer, plus one deep-shade favorite that does best with light feeding once it's rooted [C11, C12, C13, C14, C17]."
- **Before (P10 — Chinese Evergreen):**
  "Mississippi State Extension puts plain green Chinese Evergreen in low light at twenty-five to seventy-five foot-candles, while bright variegated types like White Rajah need medium light at seventy-five to one hundred fifty [C11]. NC State lists Aglaonema for deep shade — under two hours to zero direct sun [C12]. Snip a stem with at least two leaves, and don't use cold tap water [C12]."
- **After (P10 — bỏ 2 tên trường ngoài CITE_ZONE để sạch L14, bỏ chi tiết ngoài nguồn `"at least two leaves"`):**
  "Plain green Chinese Evergreen's fine in low light at twenty-five to seventy-five foot-candles, while bright variegated types like White Rajah need medium light at seventy-five to one hundred fifty [C11]. It'll even take deep shade — under two hours to zero direct sun [C12]. Take a stem cutting, strip any leaves below the waterline, and don't use cold tap water [C05, C12]."
- **Before (P11 — Lucky Bamboo):**
  "Arkansas Extension says it's easy to keep going in plain water for a year or more [C13]."
- **After (P11 — bỏ tên trường ngoài CITE_ZONE cho L14):**
  "It's easy to keep going in plain water for a year or more [C13]."

### Vùng 6 — P15, P16, P17 (M3 Philodendron & Arrowhead Vine · Sửa R1 CHẶN #6 & NÊN SỬA #9)
- **Before (P15):**
  "Next up are two compact apartment picks that root fast in water and stay tidy on a shelf — though here's the honest part, extension guides confirm easy water rooting rather than multi-year permanence without food, so plan on light feeding once roots fill in [C18, C19]."
- **After (P15 — bỏ "root fast" & "extension guides" & "multi-year permanence"):**
  "Next up are two compact vines that root easily in plain water and stay tidy on a dim shelf [C18, C19]. Fair warning, though — rooting easily isn't the same as living for years on plain water alone, so plan on that quarter-strength feed once new leaves open [C14, C18, C19, C22]."
- **Before (P16 — Heartleaf Philodendron):**
  "Plant number four's Heartleaf Philodendron. It's a forest-floor vine that handles low light down to twenty-five foot-candles [C18]. Snip a three- to five-inch stem with at least one node, strip lower leaves cleanly, and keep the water near seventy degrees [C05, C18]. Cold winter tap water'll stall it right out."
- **After (P16 — đúng C18 nhiệt độ phòng ~70°F + bỏ "forest-floor" ngoài ledger):**
  "Plant number four's Heartleaf Philodendron — a trailing vine that hangs on down to twenty-five foot-candles, right in your north-window or lamp-lit range [C08, C18]. Snip a three- to five-inch stem with one node, strip lower leaves cleanly, and keep the room near seventy degrees — don't shock it with cold tap water [C05, C12, C18]."
- **Before (P17 — Arrowhead Vine):**
  "It sits right alongside pothos and philodendron on Maryland's list of houseplants that root easily in tap water [C19]."
- **After (P17 — bỏ tên trường Maryland gần ASPCA cho L14, thêm chi tiết cắt cành 3–5 inch 1 đốt C19):**
  "Just like pothos and philodendron, snip a three- to five-inch stem with one node and it'll root easily in plain tap water [C19]."

### Vùng 7 — P18 & P19 (M4 Pet Safety YMYL + Spider Plant · Sửa R1 NÊN SỬA #9 & #10)
- **Before (P18):**
  "Six of these seven plants can cause mouth pain or upset stomachs in pets [C23, C24]. Only plant number six's on the ASPCA safe list for cats and dogs: the Spider Plant [C25]."
- **After (P18 — bổ sung disclaimer YMYL gọi bác sĩ thú y / ASPCA Poison Control + lưu ý C25 ăn nhiều lá vẫn nhẹ bụng; giữ "on the ASPCA safe list" vì compliance_scan chặn substring "toxic to cat"):**
  "Six of these seven plants can cause mouth pain or vomiting in pets — if yours ever chews one, don't wait, call your vet or ASPCA Poison Control right away [C23, C24]. Only plant number six's on the ASPCA safe list for cats and dogs: the Spider Plant — though chewing lots of any leaf can still upset a tummy [C25]."
- **Before (P19 — Spider Plant):**
  "Plain tap water isn't a long-term home for a spider plant [C20]. It'll look great in a jar for months, and it's the safest bet for pet owners [C25], but long-term it'll need weak liquid food or a move to potting mix once roots hit an inch [C20, C26]."
- **After (P19 — tách rõ mốc ngắn hạn vs chuyển đất lúc rễ 1 inch / hoặc phân loãng, thêm vị trí sáng C09):**
  "It's the safest bet for pet owners near your brighter low-light spot [C09, C25], but plain water's only a short-term start — move it to potting mix once roots hit an inch, or switch to diluted plant food if you keep it in water [C14, C20, C26]."

### Vùng 8 — P21, P22, P24 (Peace Lily & M5 · Sửa R1 GỢI Ý)
- **Before (P21):** "...keep only the roots underwater with the crown dry [C03, C05]."
- **After (P21):** "...keep the leaves out of the water [C03, C05]."
- **Before (P22):** "That's why Peace Lily sits right on the borderline."
- **After (P22):** "Now, here's why Peace Lily sits right on the borderline."
- **Before (P24):** "If the jar ever turns hazy, dump it right away and let the jar stay clean [C04]."
- **After (P24):** "If the jar ever turns hazy, dump it out, wash the jar, and refill with fresh water [C04, C06]."

### Vùng 9 — P25 & P26 (Kết bài · Sửa R1 CHẶN #7 — L23 ≤ 20s)
- **Before (P25 + P26, 79 từ ≈ 28,7s):**
  "You don't need a green thumb for this, folks — nothing fancy at all. Tonight, strip every leaf below the waterline, check your window distance, and put a five-minute Sunday scrub on your calendar [C05, C06, C09].
  So grab a clean jar, pick the plant that fits your light and your pets, and try the seven-day rhythm. Which one are you starting first? Tell me in the comments, and watch our original seven-plant guide next. Keep it simple, keep it clean. Happy gardening."
- **After (P25 gọi lại L16 = 25 từ; P26 từ `ENDING_FROM` = 39 từ ≈ 14,2s):**
  "You don't need a green thumb for this, folks — tonight, walk your rooms for that window check and strip every leaf below the waterline [C05, C09].
  So grab a clean jar, pick what fits your light and pets, and tell me in the comments which one you're starting first — then watch our original seven-plant guide next. Keep it simple, keep it clean. Happy gardening."
