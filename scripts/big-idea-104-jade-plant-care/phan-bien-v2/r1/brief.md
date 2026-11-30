You are an independent, demanding script editor for a faceless YouTube gardening channel in the US.
Reply in **Vietnamese**; quote script sentences in their original English.

**Video:** "Jade Plant Care in Winter: 3 Mistakes Behind Dropping Leaves" · ~10′ · format Problem-Fix (3 sai lầm mùa đông + phần thưởng ra hoa) · vòng phản biện 2.
**Audience:** American home gardeners 35–60+ (core 60–80), mostly mobile or TV, listening more than reading.
**Voice:** an educator retelling research (extension services, USDA, ASPCA). The narrator never grew, tested or saw anything personally. AI voice.
**Lời hứa của title:** lá jade (Crassula ovata) trồng trong nhà rụng mùa đông thường do 3 thói quen chăm — #1 tưới như mùa hè (C01, C03, C04) · #2 chỗ quá tối (C13–C16) · #3 kính lạnh & gió lùa ban đêm (C20–C23); gọi tên đủ 3 trước 0:20, giao #1 từ 0:44. KHÔNG hứa hết rụng lá, KHÔNG hứa hoa (C28).
**Loop đã khai:** A «right there in the leaves» ~0:27 → «Now, about those leaves I promised you could read» ~1:46 · B «the sunniest window in the house can be the wrong spot» ~3:30 → «At night, that window can turn into one of the coldest spots» ~6:11 · C «But only if you get one thing right at night» ~5:31 → «Here's the first half of it» ~6:50 → «The dark has to stay dark» ~8:06 *(chỉ để người phản biện kiểm có đóng thật không)*.

Read ONLY the files in this folder: `script.md` (the TTS script; the header above `## TTS SCRIPT` holds production notes and keys like ACTION_TIP / PROMISE_OK) and `research-brief.md` (section **A. Claim Ledger** with IDs C01, C02… is the single source of truth; also B. Disagreement Ledger, Consensus Principles, Story Bank, YMYL, NEED DATA). `allowed-numbers.json`, if present, lists every number the script may say. Do not edit files. Do not browse the web.
**Vòng 2:** chỉ soi các đoạn trong `vung-da-sua.md` (bản [SAU] + đoạn liền trước/sau trong `script.md`); phần còn lại đã qua vòng 1. Mục 1–4 chỉ báo lỗi trong vùng đã sửa hoặc lỗi mới do sửa sinh ra (vd loop lệch, nhịp, mâu thuẫn với đoạn không sửa). Chấm lại phần mở /35 (phần mở có đổi ở Vùng 1). Lưu ý: khối thú cưng đã dời từ M4 lên M2 (sau câu cửa sổ Nam/Tây) — kiểm vị trí và đủ hedge YMYL. Title đang chờ user đổi (L17) — không cần đề xuất lại title.


Report real problems only, one line each:
`[MỨC] mục · @mm:ss (≈165 wpm) · vấn đề`
`   Before: "câu gốc nguyên văn"`
`   After:  "câu sửa dùng được ngay — tiếng Anh, giọng kênh, chỉ dùng dữ kiện có mã C.."`
MỨC = **CHẶN** (sai nguồn, nguy hiểm, vi phạm luật dưới) · **NÊN SỬA** · **GỢI Ý**.
**CHẶN và NÊN SỬA bắt buộc có `Before → After` (L25)**; xoá cả câu thì ghi `After: (xoá)`, kèm câu nối nếu cần. GỢI Ý được bỏ After.
**Luật cho bản After (L25, thêm 22/11):** After chỉ dùng dữ kiện có mã C.. (ghi mã ở cuối dòng `After`), **không thêm lời hứa mới** (vd «exact», «guaranteed», «won't rot»), viết bằng giọng kênh: nói rút gọn (that's / you'll / don't / it's), không chữ sách vở. Orchestrator sẽ chạy `script_lint` trên mọi After — After trượt lint hoặc thêm claim không mã sẽ bị bác.
**Không chấm điểm trơn:** mỗi điểm phải kèm câu trích làm bằng chứng. Mỗi mục 1–6 dưới đây kết thúc bằng **một** trong hai dòng: `Đã soi: <những gì đã kiểm> — không thấy lỗi` hoặc danh sách lỗi. Mục không có dòng nào = coi như chưa kiểm.

1. **Dữ kiện theo Claim Ledger.** Mỗi câu nêu dữ kiện có khớp một dòng C.. không (giá trị, phạm vi áp dụng, mức chắc chắn)? Câu nào nói quá nguồn (claim-scoping CR4: "chỗ X được, chỗ Y không / số best-case")? Chi tiết không có trong brief? Số không có trong `allowed-numbers.json`? Mâu thuẫn giữa các câu? **Trình tự làm sai** (bảo làm bước sau trước khi có bước trước; mẹo "làm ngay" chạy trước bước nó cần)? Lời khuyên trái một nguồn trong ledger?
2. **An toàn.** Thú cưng / trẻ em (ASPCA): có cảnh báo, đúng chỗ, không chôn vùi? YMYL (ăn được, sức khoẻ, hoá chất) có disclaimer? Lời khuyên có thể làm chết cây hoặc gây hại thật ở vùng lạnh (USDA zone, sương giá) mà không khoanh vùng?
3. **Chính sách YouTube + nội dung "inauthentic".** Nhân chứng / người thân / người xem / hàng xóm bịa, câu tự nhận uy tín cá nhân (L11) · narrator tự trồng / tự thử (X5: "I grew, I tested, in my garden, for years") · conspiracy hay "họ giấu bạn" (X1) · health-fear (X3) · cơ chế nguy hiểm, oversimplify (X4) · claim tuyệt đối (guaranteed, 100%, miracle, cure, never fails — X2) · nhãn tuổi người xem trên title (L9).
4. **Giữ chân.** 0–20 s có bằng chứng / con số cho claim của title (L6)? Lời hứa của title được trả lời trong 60 s (L3)? Giây 38–60 không có lộ trình / preview / danh sách nguồn (L4, L15)? Phút 4–6 có tension mỗi 60–90 s (L5)? Lập **bản đồ loop** (gieo @ · trả một phần @ · đóng @) — loop nào treo **> 180 s** giữa hai mốc (L27), loop nào không bao giờ đóng, câu nào chỉ nhắc «nhớ đợi…» mà không trả gì (đó không phải mốc)? Đoạn nào chết > 60 s (định nghĩa, liệt kê, lặp)? Chữ hứa trên title ("Easy", "Fast", "No…", "Years") có mục nào phủ định không (L17)? Cite chung chung lặp khuôn ("the guides say…") (L19)? Đọc lại chuỗi số (L18)? **Bước làm đầu tiên / mục #1 trước giây 45 (L24)?** **Có câu hỏi bình luận về hoàn cảnh người xem ở 2:30–4:00 (L22)?** **Phần kết ≤ 20 s, không tóm tắt lại quy trình, không tả cảnh (L23)?**
5. **Chấm phần mở (0–60 s) — 7 tiêu chí × 5 điểm = /35:**
   ① có câu hỏi hoặc loop cụ thể trong 10 s · ② bằng chứng hoặc con số trước giây 20 · ③ trả lời lời hứa của title trong 60 s · ④ dựng được bằng footage thật hoặc đồ hoạ (không cần cảnh không quay được) · ⑤ đúng Claim Ledger · ⑥ đúng giọng kênh (educator, ấm, không gắn tuổi) · ⑦ khác góc các video cùng chủ đề *(jade phổ biến: «7 Jade Plant Care Tips» 742K · «Jade Plant Problems and Pests | Save a DYING Crassula Ovata» 790K · «If I Only Knew These Jade Plant Tips 5 Years Ago» 530K · góc thân to/uốn thành cây/bonsai rất nhiều)*.
   Ghi điểm từng tiêu chí. **Dưới 28/35 → viết lại phần mở** (≤ 120 từ, chỉ dùng dữ kiện có mã C..).
6. **Cảnh báo cho người dựng.** Chỗ hình gợi ý rủi ro: cây hoặc vật dễ nhận nhầm, cảnh thú cưng gần cây độc, footage có thể trái lời đọc, chỗ cần thẻ nguồn trên màn hình.

Kết thúc bằng: **Hook: <điểm>/35** · **3 điểm mạnh nhất** · một dòng kết luận **ĐẠT / ĐẠT CÓ SỬA / KHÔNG ĐẠT**. Tối đa 70 dòng.

---

## ✅ ACTIVE RULES" (~15 dòng). Phần dưới là evidence.
updated: 2026-11-26
---

# Lessons Learned — Garden US

> Mỗi lesson = 1 RULE hành động được, rút từ retro thật. Audit script mới phải kiểm script
> chống lại block ACTIVE RULES bên dưới: "Video này có lặp lại sai lầm nào đã biết không?"
>
> **3 cấp bài học** (thêm 12/10/2026):
> | Cấp | Nghĩa | Audit xử lý |
> |---|---|---|
> | ✅ **ACTIVE** | Đã chứng minh trên **chính kênh mình** (retro thật / A/B của kênh) | Vi phạm = 🔴, bắt sửa trước GATE |
> | 🧪 **TESTING** | Rút từ đối thủ / teardown, **chưa kiểm** trên kênh mình | Thiếu = 🟡 gợi ý, ⛔ không chặn GATE (trừ AVOID an toàn X1–X4) |
> | 🗄️ **RETIRED** | Bị số thật phản chứng (một phần hoặc toàn bộ) | ⛔ Không áp. Giữ lại kèm lý do để khỏi học lại sai |
>
> **Thăng cấp TESTING → ACTIVE:** ≥3 video của kênh cho cùng kết quả (ghi trong Evidence log). **Hạ cấp → RETIRED:** retro/số thật cho kết quả ngược, ghi rõ video + số.

## ✅ ACTIVE RULES — audit đọc block này

| ID | RULE (luôn / đừng + cụ thể) | Nguồn |
|----|------------------------------|-------|
| **L1** · **L8** · **L28** 🔴 | **[NGÁCH & TỆP MỸ]** **L1:** **ĐỪNG** chọn cây exotic/niche người Mỹ không biết (vd thanh long, tamarillo) → AVD & tỷ trọng US chết. Chỉ chọn cây phổ biến hoặc gắn cây lạ vào cây quen.<br>**L8:** **ĐỪNG** đi off-niche fear (snakes/deer generic) — chết cả AVD lẫn CTR. Lợi ích ergonomic vẫn dùng được **trong NỘI DUNG và trong hook**, ⛔ **KHÔNG** dán lên title (L9 ghi đè phần đó).<br>**L28:** **CẤM** bật Auto-dubbing hoặc gắn Localization (dịch tiêu đề/mô tả) cho **bất kỳ ngôn ngữ nào ngoài `en-US`** trên kênh Garden US; gỡ sạch ngôn ngữ lạ **trước khi bấm Public** (`translate_es: false`). | L1: seed: Tamarillo AVD 11.7% · Dragon Fruit 11.2% US<br>L8: retro 07/04: "Snakes" AVD 14.3%<br>L28: OAuth audit 26/11: 19–21 localizations trên 4 video mới kéo 60–88% mẻ thử sang IN/ID/PL/BR (AVD 3–18% vs US 24–30%) |
| **L2** | **LUÔN** kèm outcome cụ thể cho mọi claim counter-intuitive (không chỉ "tốt hơn" → "+X% / trong Y ngày"). | seed: "Pulling Weeds" AVD 18.8% |
| **L4** · **L15** 🔴 | **[VÙNG 38–60 s]** **L4:** **LUÔN** cài 1 open loop xuyên giây 40–55 (đừng chuyển sang "preview/giới thiệu" tại đây).<br>**L15:** **ĐỪNG** đặt lộ trình / preview / danh sách nguồn ở **giây 38–60**. Lộ trình ≤1 câu, sau giây 60; danh sách nguồn chuyển xuống mô tả. (Áp dụng cụ thể của L4.) | L4: seed: hook drop zone toàn kênh<br>L15: audit 062: "Here's the plan…" + 5 tên trường đọc ở 0:42–1:15, trùng vùng rơi 40–55s của kênh (L4) |
| **L5** | **LUÔN** thêm tension layer mỗi 60–90s ở phút 4–6; video Problem-Fix bật Jenga Retention. | seed: mid-roll dip -11% |
| **L6** · **L24** · **L3** 🔴 | **[MỞ ĐẦU 0–60 s]** **L6:** **LUÔN** đặt bằng chứng/con số chứng minh claim counter-intuitive **trước giây 20** (không để đoạn giải thích dài đi vòng). Với title-claim sốc, vùng chết là giây 20–33, KHÔNG phải 40–55.<br>**L24:** **LUÔN** giao **bước làm đầu tiên hoặc mục #1 ≤ giây 45 (≈ 124 từ)** với video how-to / listicle / theo mùa — không giảng lý thuyết trước bước đầu, không giấu đáp án quá 60 s. Vẫn cài được loop của **mục hay nhất** xuyên giây 40–55 (L4); đây là bản chặt hơn của L3. Khai `FIRST_STEP: <cụm nguyên văn>` ở header. Kiểm: `tools/script_lint.py` (L24).<br>**L3:** **LUÔN** deliver lời hứa của title trong 60s đầu. Title bait không deliver = high views, low AVD. | L6: retro: "Pulling Weeds" -29.5% @20-30s (AVD 18.8%) + "Pesticides" -20.8% @22-33s (AVD 20.8%) + retro 07/04: "Snakes" -35.1% @20-30s (AVD 14.3%) · "STOP Composting" -22.5% @22-34s (AVD 20.1%) · "Deer" -11.8% @19-25s — **5 video cùng pattern**<br>L24: User duyệt 22/11/2026, dựa trên L3 + L6 (5 video rơi ở giây 20–33 khi bằng chứng đến muộn). *Chưa có retro.*<br>L3: seed: "Pesticides" 30k views / AVD 20.6% |
| **L7** | **ĐỪNG** viết video >10 phút theo mặc định (watch-budget kênh ~195s → 17-19′ = AVD trần 14-20%). Vượt 10′ CHỈ khi bảng Spine chứng minh payoff dày đủ — "7 Plants in Water" 13:56 đạt AVD 49%/409s là ngoại lệ EARNED, không phải default. Target: **10–12′** (`video_length` config, user duyệt 22/11/2026 — C5). | retro 07/04: "STOP Composting" 19:04 → AVD 20.1% · "Snakes" 16:58 → AVD 14.3% vs "7 Plants Water" 13:56 → AVD 49% |
| **L9** · **L9b** 🔴 🟡 | **[NHÃN TUỔI]** **L9:** **ĐỪNG** đặt chữ chỉ **TUỔI NGƯỜI XEM** vào **TIÊU ĐỀ hoặc CHỮ TRÊN THUMBNAIL**: `Senior` · `Over 60` · `Over 65` · `for Elderly` · `No Bending` · `No Back Pain`. Nhãn tuổi nói với mọi người dưới 60 rằng "không phải cho bạn" **trước khi họ kịp bấm** → sập **impressions + CTR**, ⛔ KHÔNG sập AVD. **Ergonomic vẫn được — đóng gói phổ thông**: `No Soil Needed!` ✅ · `Plant Once, Done Forever` ✅ thay vì `No Back Pain` ❌ · `No Bending` ❌.<br>**L9b:** **Danh tính "senior" sống ở CẤP KÊNH (tên · avatar · mô tả · giọng), ⛔ KHÔNG ở cấp video.** Muốn phát tín hiệu cùng khán giả mà không loại ai: dùng **tuổi của NGUỒN**, đừng dùng tuổi của NGƯỜI XEM — `Grandma's…` · `Amish…` · `Our Grandparents…` · `Old Gardeners…` · `Poor Gardeners…` · `Before bagged soil existed…`. Cùng chạm người 60–80, nhưng người 35 tuổi vẫn bấm. | L9: 4 nguồn độc lập — xem evidence log 09/02<br>L9b: Evergreen Seniors (119K sub, tên kênh có "Seniors"): top-10 view **0/10** có chữ chỉ tuổi; heritage framing chiếm phần lớn |
| **L10** 🔴 | **LUÔN** đo keyword vidIQ (US, có `searchDemandGrowthPct`) + soi outlier cùng chủ đề **TRƯỚC khi chốt title**; keyword chính (exact phrase) nằm trong ~25 ký tự đầu khi video how-to / theo mùa / nhu cầu tăng ≥+30%. ⛔ ĐỪNG ra title thuần tò mò khi keyword đang tăng mạnh. Chi tiết: `title-keyword-strategy-en.md` § KEYWORD-FIRST GATE. | 2026-10-05 big-idea-058: "how to plant garlic" +315% (15,990/th) nhưng title đầu không có cụm — user phát hiện, đổi title |
| **L11** 🔴 | **ĐỪNG** dùng nhân chứng / người thân / hàng xóm / người viết thư bịa ("a viewer in Ohio wrote in", "a neighbor of mine", "my grandmother gardened…", "a gardener I spoke with") hoặc câu giọng AI tự nhận uy tín cá nhân ("Trust me on this", "I mean it", "I read every single one"). Social proof chỉ khi có comment/thư thật + link trong research-brief. Ký ức đa thế hệ chỉ ở dạng chung hoặc câu hỏi cho người xem. | YouTube "inauthentic content" (đổi tên 15/7/2025) + audit 2026-10-09: ≥8 script cũ (001, 004, 005, 008, 009, 013, 014, 018) có nhân chứng/người thân bịa trong khi kênh dùng giọng AI |
| **L12** 🔴 | **ĐỪNG** lặp khuôn: chạy `python tools/originality_check.py <script.md>` ở Pha D — **≤3 câu trùng nguyên văn** (≥4 từ, trừ whitelist chữ ký) với mỗi script trong 5 script gần nhất; tiêu đề bước, câu mở đoạn kết, identity CTA, câu tease video kế phải viết riêng; cùng một bộ xương tối đa **2 video liên tiếp**. | Chính sách: "templated storylines… minimal… value", "generic or unoriginal templates giving the impression of mass production" · audit 2026-10-09: 059↔060 trùng 7 câu + 9 cue khung; câu tease avocado lặp 3 video liền |
| **L13** 🔴 | **LUÔN** có 1 **Editorial Signature**/video — thứ không nguồn nào có sẵn, do kênh tự tổng hợp: bảng đối chiếu chỗ các nguồn khác nhau · phép tính riêng từ số có nguồn · dòng thời gian tổng hợp · Q&A từ comment thật · kiểm chứng mẹo đang lan truyền. Ghi thành hàng riêng trong retention-spine. | Chính sách cho phép "same intro and outro… but the bulk of your content is different" → phần thân phải có giá trị biên tập riêng |
| **L14** · **L19** 🔴 | **[TRÍCH NGUỒN]** **L14:** **ĐỪNG** đọc tên trường/cơ quan sau mỗi dữ kiện. Tên nguồn bằng giọng **≤1 lần / 90 giây** và **≤2 tên trong 30 giây**; còn lại nói gộp ("the extension guides agree…", Consensus Synthesis) — nhãn nguồn hiện trên màn hình gánh phần trích dẫn. Ngoại lệ: vùng Editorial Signature khai `CITE_ZONE:` (bảng bất đồng). Kiểm: `tools/script_lint.py`.<br>**L19:** **ĐỪNG** cite sau từng dữ kiện, kể cả khi đã bỏ tên trường. "The guides say…", "every guide…", "the guides are clear", "all agree" cũng là cite (cùng một khuôn → nhàm). **NÓI THẲNG dữ kiện** ("Cut three to four inches.") — uy tín nằm ở **thẻ nguồn trên màn hình**. Chỉ cite bằng giọng ở 5 chỗ: ① số trung tâm lần đầu · ② nguồn **bất đồng** (CITE_ZONE) · ③ **YMYL** (thú cưng, hóa chất) · ④ bác claim phổ biến/đối thủ · ⑤ **thừa nhận giới hạn** ("the research we found doesn't say…"). Ngân sách **≤1 cite chung chung / 300 từ**; **cấm tuyệt đối hoá** (every/all/are clear) vì ta chỉ đọc 3–6 trang. Kiểm: `tools/script_lint.py` (L19). | L14: audit 062 (18/10/2026): "says" ×36, New Hampshire ×24, Illinois ×16 → 61 tên / 18′ (ngân sách 12). Khán giả 60–80 tuổi nghe qua TV: tên trường thành tiếng ồn. *Chưa có retro — xét lại tại retro 062.*<br>L19: big-idea-091 lô 1 (24/10/2026): 6 cite chung chung / 1.100 từ, cùng khuôn "the guides…" ×3, 3 chỗ tuyệt đối hoá — user thấy lặp và nhàm dù lint L14 PASS (L14 chỉ đếm tên trường; bỏ tên thì thay bằng "the guides"). Lô 4 cùng video: thay "the guides" → "page" → "Nothing we read…" (×4) cũng lặp y hệt — **đổi chữ không phải sửa lỗi**; lint L19 đã mở rộng bắt "page(s)", "we read/found/couldn't find", "in what we read". Khi thừa nhận giới hạn: mỗi lần một cách nói khác, hoặc bỏ hẳn nếu không cần. *Chưa có retro.* |
| **L16** · **L23** 🔴 | **[MẸO HÀNH ĐỘNG + KẾT]** **L16:** **LUÔN** đưa **mẹo hành động** (miễn phí, làm ngay, cá nhân hóa) lên **≤3:00**, đặt đúng chỗ nó trả lời câu hỏi của khán giả; phần kết chỉ **gọi lại**. Khai `ACTION_TIP: <cụm nguyên văn>` ở header script.<br>**L23:** **LUÔN** kết bài **≤ 20 giây (≤ 55 từ @165 wpm)** tính từ sau payoff cuối: identity CTA + câu hỏi + mantra + `Happy gardening.` **ĐỪNG** tóm tắt lại quy trình («So here's the plan…», «To recap…», «Quick recap») và đừng tả cảnh ở phần kết («Picture a frosty morning…»). Mẹo hành động gọi lại (L16) đặt **trước** phần kết, gói trong 1 câu. Khai `ENDING_FROM: <cụm nguyên văn mở phần kết>` ở header. Kiểm: `tools/script_lint.py` (L23). | L16: audit 062: bài test "write sun or no sun" (trả lời câu "cửa sổ nhà tôi được mấy giờ sáng?" ở 2:30) bị đặt ở 17:27 — khi phần lớn người xem đã rời<br>L23: User duyệt 22/11/2026. Ví dụ 099: từ «So here's the plan» tới hết ≈ 145 từ ≈ 53 s, trong đó ~60 từ đọc lại kế hoạch đã nói. *Chưa có retro — đọc đường cong 60 s cuối của 3 video kế.* |
| **L17** 🔴 | **LUÔN** kiểm **từng chữ hứa trên title** ("Easy", "Fast", "No…", "Never", "Guaranteed") với **mọi mục** trong video. Một mục phủ định chữ đó → đổi chữ (vd "5 Can Use a Window") hoặc khai `PROMISE_OK: <chữ> — <lý do>`. Kênh lấy trung thực làm thương hiệu thì chữ hứa sai là vết nứt lớn nhất. | audit 062: title "5 Easy" nhưng hẹ 12 tuần, củ cải "nguồn không nói", microgreens "best under grow lights", xà lách hướng Bắc "plan on a lamp from day one" |
| **L18** 🔴 | **ĐỪNG** để giọng đọc lại chuỗi số đã nói (≥4 cụm "số + đơn vị" trong ~150 từ). Bảng tổng hợp để **thẻ đồ họa** mang số; giọng chỉ nói **quy luật** ("lá chịu sáng yếu, quả thì không"). Kế hoạch áp dụng được nhắc số nếu khai `RECAP_OK:`. Thời gian tiết kiệm dành cho 1 chuyện có thật (Story Bank). | audit 062: bảng 11:09 đọc lại 5 cụm số (~40s) trong khi GFX-TABLE đã hiện đúng các số đó |
| **L20** 🟢 | **ĐƯỢC DÙNG** khung đảo niềm tin **"Stop [việc quen làm] — [cách khác] Instead / Never Buy [X] Again"** — tách khỏi khung **sợ/mất** (vẫn cấm). Đủ 4 điều kiện: ① vế sau là **thứ được thêm** (free, tiết kiệm $, cây/đất/phân miễn phí, ít công) — không phải "cây chết / độc / hỏng"; ② **không** chữ sợ trên title/thumbnail: toxic, poison, kill, dying, die, dead, warning, "Don't"; ③ cách cũ **có thật và phổ biến**, cách mới **có nguồn hạng A/B** (extension/USDA) — không bịa "sai lầm" để có cái mà đảo (X1); ④ **chứng minh claim trong ≤ 20 s** (L6 — bài học Stop Pesticides 217K AVD 20,8 % và Stop Composting rơi −22,5 % @22–34 s). Tối đa 1 video/4 dùng khung này để không thành khuôn. | User duyệt 08/11/2026. Thời kênh còn ra hit (T2–T4) khung này có mặt ở 40/81 video, hệ số ×1,39 (`references/dna-kenh.md`); 3/8 video top kênh (182K · 28K · 12K). Từ T9 kênh dùng 0/22 vì lệnh cấm SLATE W40 gộp "Don't" (khung mất) với khung đảo niềm tin. *Chưa có retro — đánh giá sau 3 video bằng `tools/du_bao.py cong`.* |
| **L21** · **L29** 🔴 | **[ĐÓNG GÓI & THUMBNAIL]** **L21:** **ĐỪNG** đưa **giọng meta hay số trừu tượng** lên **TIÊU ĐỀ hoặc CHỮ TRÊN THUMBNAIL**: `Study` · `Studies` · `Research` · `Test` · `Tested` · `Experiment` · `Science Says / What Science Found / Science Explains` · số mà người xem phải **tự đi đo** (`Count This 1 Number`, `This Number`). Số trên gói phải là **số lượng / tiền / kết quả** người xem nhận được: `50 Plants Free` ✅ · `Root These 9` ✅ · `$` ✅. «Myth vs Science» vẫn dùng làm **góc nội dung**, chỉ không dán chữ đó lên gói. Kiểm: `cach-noi-da-chot.tsv` DC010.<br>**L29:** **ĐỪNG** để AI tự vẽ chữ lên thumbnail (`no text` trong prompt ảnh nền sạch); **LUÔN** ghép chữ 2 tầng (VÀNG + TRẮNG, viền đen dày + bóng) & badge ❌/✅ bằng Canva/Photoshop hoặc Pillow (`tools/garden_thumb_real.py`) để chữ nét căng, không sai chính tả và đọc rõ trên cả **Smart TV** (2–3m) lẫn **mobile** (200px). | L21: Export Studio 24/10–21/11: 7 tiêu đề meta đều tụt (CTR 1,35–2,22% vs 7,82% đối chứng)<br>L29: Audit 26/11 (user duyệt): CTR video mới ≤45d tụt còn 2,58% (catalog cũ 4,35–8,58%), Smart TV tụt 59,5%→29,4% |
| **L26** 🔴 | **[GIỌNG DÂN DÃ — E7]** **LUÔN** viết lời đọc như người làm vườn Trung Tây chân chất nói chuyện bên hàng rào (kiểu «bà nội Ohio»), **không** như người đọc tài liệu, **không** cao bồi Texas («y'all», «reckon»). Chân chất nằm ở **cách nói**, không ở chuyện riêng của người kể (Narrator Integrity vẫn đứng). Máy kiểm (`tools/script_lint.py` E7, sổ `references/giong-dan-da.tsv`): 0 từ sáo / khuôn AI · chữ sách vở ≤ 1/600 từ (có chữ thay) · **≥ 40 % câu (≥ 5 từ) có dạng rút gọn** (mục tiêu 50 %) · **≥ 1 thành ngữ / so sánh nhà nông** (mục tiêu 2, không lặp qua các bài) · **≥ 1 dấu dân dã** (folks, fair warning, come spring…) · giọng tài liệu («tables / pages / sources / rated») ≤ 10/1.000 từ (mục tiêu ≤ 4). Áp cho kịch bản mới, không sửa bài đã đăng. | User duyệt 22/11/2026. Đo 22/11: 4 kịch bản mẫu người thật (`voice-samples/`) có 39–49 % câu rút gọn, giọng tài liệu 0/1.000 từ; kênh 062 · 094 · 098 · 099 chỉ 25–28 %, thành ngữ 0–1, bài 099 giọng tài liệu 12,5/1.000 từ. *Chưa có retro — so AVD và bình luận của 3 video đầu qua cổng với 3 video trước.* |
| **L25** 🔴 | **LUÔN** có **người phản biện đóng gói** (`templates/brief-phan-bien-dong-goi.template.md`) chạy ở vòng 1 của Bước 3R, song song với người phản biện script. Mọi lỗi **CHẶN / NÊN SỬA** của cả hai phải kèm **`Before → After`** (câu gốc → câu sửa dùng được ngay). Lỗi không có After = chưa đủ để người biên tập sửa, trả lại người phản biện. **Thêm 22/11 (bài học từ đánh giá ngoài hook 100):** ① Bản **After** của người phản biện là **bản nháp mới** — orchestrator chạy `script_lint` (+ `--hook` nếu là phần mở) và đối chiếu Claim Ledger **trước khi** đưa vào danh sách quyết định D; After trượt cổng hoặc thêm claim không có mã = bác. ② **Cấm chấm điểm trơn:** mỗi điểm phải kèm câu trích làm bằng chứng; mỗi mục kiểm ghi «Đã soi: … — không thấy lỗi» hoặc chỉ ra lỗi; điểm không có bằng chứng = không tính. ③ Người phản biện phải được cấp bằng chứng (Claim Ledger) — người phản biện không có ledger sẽ đề xuất lời hứa sai. | User duyệt 22/11/2026. Điểm gãy kỳ 24/10–21/11 nằm ở **CTR** (6 video gần nhất 1,35–2,6 % so với 6–8 % của video cũ), trong khi 3R trước đây chỉ đọc script. · Đánh giá ngoài hook 100 (22/11): chấm 9/10 không kiểm claim; bản ghép đề xuất trượt E7 (14 % câu rút gọn) và hứa «exact drying time» trong khi nguồn bất đồng (D2). |
| **L27** 🔴 | **ĐỪNG** để một loop treo quá **180 giây** giữa hai mốc liền nhau (gieo → trả, hoặc gieo → **trả một phần** → trả). Mốc giữa phải là **trả một phần thật** (một mảnh đáp án), không phải câu nhắc «nhớ đợi tới bước 3». Chặn từ bản vẽ: bảng Spine [2.5] ghi giờ gieo/trả của từng loop; script khai `LOOP: <cụm gieo> .. [<cụm trả một phần> ..] <cụm trả>` ở header. Không trả sớm được thì **đừng gieo loop đó ở hook** — gieo loop gần hơn (đóng ở M1) và mở loop xa ở cuối phần ngay trước nó. Kiểm: `tools/script_lint.py` (L27). | SOP user 22/11 («Open Loop > 2 phút = đánh rớt») · retro tự động 092/093: rơi −23,6 % @23–34 s và −25,0 % @20–30 s đúng câu hứa/tease không giao · 099: loop «2 cây bị loại» treo 267 s (0:13 → 4:40) · outline 100 bản đầu: loop «khô bao lâu» 0:28 → 6:30. User duyệt 22/11/2026. *Chưa có retro trên video áp luật.* |

> ### 🧹 Vệ sinh luật (C4 — user duyệt 22/11/2026)
> 1. **Trần 20 dòng ACTIVE.** Luật mới chỉ vào ACTIVE khi có số của **chính kênh**; còn lại vào 🧪 TESTING (thiếu = 🟡, không chặn GATE).
> 2. Luật trùng chủ đề **gộp thành 1 dòng**, giữ nguyên mã cũ trong ô ID (lint, brief, skill vẫn gọi được L14, L19…).
> 3. Luật ACTIVE **60 ngày chưa có số** trong `research/kiem-dinh-ky/latest.md` mục «Chấm luật» hoặc Evidence log → phiên kiểm định đề xuất hạ xuống TESTING (chờ user duyệt).
> 4. Thăng TESTING → ACTIVE: ≥3 video cùng hướng. Hạ ACTIVE → RETIRED: số kênh ngược hướng ≥3 video.

> **L14–L18 kiểm tự động:** `python tools/script_lint.py <script.md> [--wpm 165]` ở Pha D (exit 1 = có 🔴). wpm mặc định 165 = giọng Key gardent đo thật.
> ⚠️ L14–L18 vào ACTIVE theo quyết định user 18/10/2026, căn cứ audit 062 + L4 — **chưa** qua ≥3 retro như luật thăng cấp. Retro 062 và 2 video kế tiếp phải ghi kết quả vào Evidence log; số thật phản chứng → hạ RETIRED.

> Khi audit phát hiện script vi phạm 1 rule → flag 🔴 và yêu cầu sửa trước GATE.

> ### ⚠️ L9 vs L8 — vì sao AVD nói dối ở đây
>
> L8 rút từ `Nbe6-9amQa8` (AVD 49%) và gọi đó là "công thức thắng của kênh". **Số AVD đó đúng.**
> Nhưng AVD chỉ đo **người đã bấm vào** — nó ⛔ không nhìn thấy đám đông chưa bao giờ được đưa video ra trước mặt.
> Chấm lại bằng **tổng giờ xem**, thứ thuật toán thật sự đếm, thì công thức đó **thua 20,7 lần**.
>
> ⇒ **Khi chấm title, đừng chấm bằng AVD.** Chấm bằng `views × AVD × duration`, hoặc bằng `views_5d` so với `median_5d_views` trong `channel-health-latest.json`.

### 🧯 Báo nhầm đã biết của người phản biện (Bước 3R, thêm 2026-11-08)

> Lỗi mà người phản biện (Agy / Opus) hay nêu nhưng ledger hoặc số đo đã chứng minh SAI. Orchestrator đọc bảng này khi lọc phản biện, để bác nhanh có căn cứ.
> Thêm dòng khi cùng một kiểu báo nhầm lặp lại ≥2 lần (ghi tập + lý do). Không dán bảng này vào brief của người phản biện — họ phải đọc độc lập.

| ID | Người phản biện | Kiểu báo nhầm | Vì sao sai (bằng chứng) | Tập |
|----|-----------------|---------------|--------------------------|-----|
| FP-mẫu | Agy (GohaKit, tham chiếu) | Đếm thời lượng trên bản còn ghi số bằng chữ số → báo "hụt nửa thời lượng" | `gate.py` đếm trên phần TTS @165 wpm mới là số thật | — |

### 🗄️ RETIRED — đã bị phản chứng (không áp, giữ lý do)

| ID | Phần bị loại | Lý do (số thật) |
|----|--------------|-----------------|
| **L8 — nửa "title ergonomic"** | "Title triple pain-removal ergonomic (No Soil, No Back Pain…) = công thức thắng" — phần đưa lợi ích ergonomic/nhãn tuổi **lên title** | AVD 49% của `Nbe6-9amQa8` đúng, nhưng chấm bằng tổng giờ xem thì thua **20,7×** (xem L9 + khối "L9 vs L8" ở trên). Phần còn sống của L8 (đừng off-niche fear; ergonomic dùng trong nội dung/hook) vẫn ACTIVE. |

### 🧪 TESTING — luật kênh đang thử (thêm 22/11/2026)

| ID | RULE | Nguồn |
|----|------|-------|
| **L22** 🧪 | **NÊN** đặt **1 câu hỏi bình luận ở 2:30–4:00**, hỏi về **hoàn cảnh của chính người xem** (vùng, cửa sổ hướng nào, cây đang bị gì): *"What zone are you in? Tell me in the comments."* Không xin like/sub ở đây. Khai `COMMENT_Q: <cụm nguyên văn>` ở header; bình luận ghim (`seo-en.md`) hỏi lại đúng câu đó. Câu trả lời thật là nguồn cho L13 (Q&A từ comment thật). Kết bài vẫn được hỏi lần 2. Lint: thiếu hoặc lệch vùng = 🟡 (TEST, không chặn GATE). | Áp dụng thử từ 22/11/2026 (user duyệt). Kênh hiện chỉ hỏi bình luận ở **câu cuối** (vd 099 @≈11:00), lúc phần lớn người xem đã rời. *Chưa có retro — so số bình luận / 1.000 view của 3 video kế với 3 video trước.* |

### 🧪 TESTING — Craft / Retention rules — competitor teardown (2026-06-25)

> **Cấp TESTING:** rút từ đối thủ, chưa đủ 3 video của kênh chứng minh → audit chỉ gợi ý 🟡. Riêng khối ⛔ AVOID bên dưới giữ 🔴 vì là luật an toàn/compliance, không phải giả thuyết hiệu suất.


> Rút từ 4 video viral Elias Yoder ("Amish old ways"), ĐÃ lọc brand-safe. Bổ sung cho L1–L6 (vốn từ retro AVD). Thiếu rule ADOPT = 🟡 (nên thêm); trúng AVOID = 🔴 (bắt buộc sửa).

| ID | RULE |
|----|------|
| **CR1** | Hook biến thể mạnh: failure-scenario (cảnh hỏng + $ cụ thể) / intrigue-object (1 vật thể tả kỹ nhưng giấu cơ chế) / invisible-threat thì hiện tại ("right now, under your soil…"). Bắt buộc: giác quan + second-person + 1 con số/$ + GIẤU payoff. (Giữ "Picture this" như 1 lựa chọn.) |
| **CR2** | Listicle/checklist: nêu TÊN tất cả item ngay trong preview → nhiều open-loop cùng lúc (đừng chỉ tease 1). |
| **CR3** | Problem-Elimination: giải cơ chế TRƯỚC list; nói chắc nịch CHỈ ở chỗ có nguồn (extension/USDA). |
| **CR4** | Honesty / claim-scoping: khoanh vùng mọi claim mạnh ("chỗ X được, chỗ Y không / số này best-case"). ⚠️ Là honesty về PHƯƠNG PHÁP/claim — KHÔNG tự thú narrator thiếu kinh nghiệm (giữ researcher voice). |
| **CR5** | Safety callout có biển báo (pet/child/edible) = 1 beat rõ, không chôn vùi (vd rhubarb leaf, cook beans, cây lan cần khoanh vùng). |
| **CR6** | Cost transparency + value-ratio anchor ($ cụ thể từng bước; "$5 → years of harvest"). |
| **CR7** | Hero anchor: 1 item HOẶC 1 con số lặp lại làm xương sống cả video. |
| **CR8** | Sequel tease cuối video, móc vào backlog liền mạch (series-chain binge loop). |
| **CR9** | Sensory close: kết bằng 1 câu ẩn dụ giác quan, không chỉ recap khô. |
| **CR10** | Objection-handling FAQ cuối video (deer ăn? lan? pet-safe?) → preempt nghi ngờ, củng cố trust. |
| **CR11** | "Why you never heard this" (tuỳ chọn): dùng bản SOFT-ECONOMICS ("no money in teaching this"), KHÔNG buộc tội ai. |

**⛔ AVOID (trúng = 🔴):** X1 conspiracy mọi mức (kể cả bản tinh vi) · X2 claim tuyệt đối (every/100%/guaranteed/cures/miracle) · X3 health-fear framing · X4 advice gây hậu quả thật từ cơ chế oversimplify/tranh cãi · X5 persona tự-trồng ("I grew/tested/in my garden" — giữ §narrator integrity).

> Bằng chứng nguồn: 4 teardown lưu ở memory `competitor-script-swipe-file` (workspace Team 1). Phát hiện lõi: khung retention của họ vẫn thắng KHI BỎ conspiracy/health-fear (video "$7 charcoal" là proof).

---
