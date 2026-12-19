# Phản biện Vòng 2 (R2) — `remake-003-honeyberry-vs-raspberries`
**Phạm vi:** Mục 1, 4, 6, 7 soi `vung-da-sua.md` + 1 câu trước/sau; Mục 2 & 3 chấm Compliance/YMYL trên toàn bộ `script.md` (`1.938 từ đọc ≈ 11:44` @ 165 wpm, đạt ngưỡng `10–12′` L7); Mục 5 chấm Hook (0–60s).

## 1. Dữ kiện theo Claim Ledger & Logic trình tự
[CHẶN] Mục 1 · @5:11 (1 câu trước vùng sửa Round 4) · Nói quá nguồn, không có mã C..: cả C07 lẫn C14 không hề so sánh Phytophthora giết nhiều hàng mâm xôi hơn mùa đông.
   Before: "Three to nothing already — and Round Four tackles the soil headache that kills more raspberry rows than winter ever does."
   After:  "Three to nothing already — and Round Four's all about the soggy-soil root rot that'll stall out a raspberry row [C14]."
[NÊN SỬA] Mục 1 · @6:56 (Round 5) · C15 ghi nghiên cứu **NDSU** (không phải "North Dakota growers"), và comment thật C26 (`Ugy5OMAJIV9QREg3pz14AaABAg`) không có chi tiết "learned the hard way" (rủi ro bịa backstory L11).
   Before: "Minnesota notes put that wait around two weeks depending on weather, while North Dakota growers — plus a commenter who learned the hard way — say you'll need two to three full weeks after skins turn blue [C15, C26]."
   After:  "Minnesota notes put that wait around two weeks depending on weather, while North Dakota State — plus a viewer in the comments — says you'll need two to three full weeks after skins turn blue [C15, C26]."
[GỢI Ý] Mục 1 · @2:22 (Round 2) · `"First-year primocanes grow green, second-year floricanes fruit and die"` thiếu chữ `"on summer-bearing types"`, hơi vênh nhẹ với `@8:17` (`"Fall-bearing primocane red raspberries can hand you berries that very first autumn"`).
Đã soi: Mọi con số trong vùng sửa (`-40°F`, `17–20°F`, `19°F`, `16 states`, `1/4`, `4–6 ft`, `3–4 yrs`, `25%`, `30/50 yrs`, `5–15 lbs`, `$13–$30`, `$26–$60`, `mid-1990s`, `25 yrs`, `2024`, `3,000 acres`, `pH 7.7/8.0`, `2–3 weeks`, `1/2 acid`, `2x/3x`, `Zones 2–7/8b`, `24 states`, `1890`, `1/4 inch`) khớp `C01–C26` và `allowed-numbers.json`; trình tự `FIRST_STEP` (`0:25`) → `ACTION_TIP` (`1:39`) → `Pairing` (`8:49`) → `Safety` (`10:53`) hợp lý — danh sách lỗi ở trên.

## 2. An toàn (YMYL, ASPCA, Thú cưng & Trẻ em, Vùng lạnh) — Toàn bộ `script.md`
[NÊN SỬA] Mục 2 · @0:17–0:35 (Hook) · Theo `mkt-yt-compliance/SKILL.md` § E & K.2, plant-ID disclaimer `"though you'll always want labeled Lonicera caerulea plants rather than wild honeysuckle berries"` bắt đầu ở từ thứ 83 (`@0:30–0:35`), trễ mốc **<30s** để YouTube bot quét, và chưa nêu lý do gây bệnh tiêu hóa của quả dại cho tới `@10:53`.
   Before: "Fair warning: it isn't that invasive Japanese wineberry people have been sharing online, which is already flagged as invasive in sixteen states [C21]. It's called honeyberry — also known as haskap — a hardy bush sold by specialty nurseries, though you'll always want labeled Lonicera caerulea plants rather than wild honeysuckle berries [C01, C09, C22, C23]."
   After:  "It isn't that Japanese wineberry shared online — already invasive in sixteen states [C21]. It's called honeyberry, or haskap, and you'll want labeled Lonicera caerulea from a nursery since wild honeysuckle berries can make you sick [C01, C09, C22, C23, C24]."
Đã soi: Pet/Child & ASPCA (`@10:53–11:18`: `"Amur and Tatarian honeysuckle... severe diarrhea, vomiting, and abdominal pain"`, `"there isn't ASPCA pet data for honeyberry itself, keep kids, dogs, and cats away from wild red or orange honeysuckle berries"` + `"check your local extension guide"`), giới hạn vùng ấm (`@1:42` Zone 2–6; `@9:46–10:18` veto Zone 8b Texas), không có lỗi nào khác ngoài mốc `<30s` ở trên.

## 3. Chính sách YouTube, Inauthentic & Monetization Risk Score (0–10) — Toàn bộ `script.md`
[GỢI Ý] Mục 3 · @4:01 (Round 3) · `"claim some secret government plot erased honeyberries"` dùng để bác bỏ X1 (`"That's nonsense, plain and simple"`), nhưng cụm `"secret government plot"` dễ vướng bot quét tự động; đổi thành `"some hidden catalog ban"` sẽ sạch hơn.
- **Bảng chấm 10 mục (`mkt-yt-compliance/SKILL.md` § K):**
  1. Blacklist A+G: ✅ **1/1** — không A1/A3/A4/A6; chữ `"kills"` chỉ dùng cho cây (`@0:53 "kills cane tips back"`, `@5:11 "kills more raspberry rows"` — Botanical Exception § C); A2 ở `@4:01` là bác bỏ âm mưu (`"That's nonsense"`).
  2. Disclaimer <30s (E/K.2): ❌ **0/1** — `"labeled Lonicera caerulea... wild honeysuckle berries"` bắt đầu ở `@0:30` (`30,2s–34,9s`, >30s).
  3. Pet/Kid Safety (§ I): ✅ **1/1** — `@10:53–11:18` đủ chó, mèo, trẻ em, triệu chứng C23/C24, nhãn thực vật & extension.
  4. Nutrition claims (§ G): ✅ **1/1** — 0 claim dinh dưỡng/chữa bệnh (`15 degrees Brix` `@7:11` là độ ngọt thu hoạch C15).
  5. Số liệu có nguồn: ✅ **1/1** — mọi con số bám `C01–C26` (`"ten times better"` `@0:01` được đặt lên bàn cân & hedge ở `@11:18 "not ten times better in every yard"`).
  6. Title không conspiracy (§ J / L9 / L21): ✅ **1/1** — `"Forget Raspberries! This Berry Is 10x Better (Nobody Grows It)"` không nhãn tuổi, không chữ meta, không conspiracy.
  7. Thumbnail không hù dọa người (§ J): ✅ **1/1** — PA1 (`SURVIVES -40°F / BEATS 19°F FROST`) & PA2 (`-40°F BERRY / NO SUCKERS`) thuần thực vật.
  8. Hedging language (§ D): ✅ **1/1** — `"often finish"` (`@4:40`), `"isn't totally pest-proof"` (`@4:47`), `"yields can dip in warm spots"` (`@9:46`).
  9. Không binary X vs Industry: ✅ **1/1** — Round 3 (`@4:24`) giải thích vỏ mỏng đóng lạnh C12, không công kích ngành.
  10. Botanical Exception (§ C): ✅ **1/1** — chỉ dùng cho ngọn cành & hàng mâm xôi.
- **Kiểm thêm L11/X5/X2/X3/X4 & Originality (L12–L14, L19, L26):** 0 câu `"I grew/tested/my garden"`; 2 comment thật có C26 (`@7:03`, `@10:06`, trừ 3 chữ `"learned the hard way"` đã nhắc ở Mục 1); Editorial Signature 7 vòng + bảng ghép cặp + toán 30 năm rõ nét (L13); E7 rút gọn 58,2% (64/110 câu), dân dã đủ (`"folks"`, `"Fair warning"`), giọng tài liệu 2,6/1.000 từ (`charts/notes/rated`); L14/L19 hợp lệ (`CITE_ZONE` + YMYL).
- **Tổng Monetization Risk Score:** **9/10 (`PUBLISH`, lên 10/10 sau khi kéo disclaimer `<30s` ở Mục 2)**.
Đã soi: Toàn bộ `script.md` (title, thumbnail, TTS) — ghi nhận 1 GỢI Ý `@4:01`, 1 điểm `<30s` ở Mục 2 và các chứng cứ trên.

## 4. Giữ chân & Bản đồ Loop (vùng sửa + 1 câu trước/sau)
- **Bản đồ Loop (L27):** L1 `lawn fight` (`0:43` → đóng `1:59` Round 2 = **76s**) · L2 `June advantage` (`3:38` → đóng `3:43` Round 3 = **5s**) · L3 `spit-out mistake` (`6:15` → đóng `6:34` = **19s**) · L4 `1-bush trap` (`8:10` → đóng `8:27` = **17s**) · L5 `climate veto` (`9:34` → đóng `9:37` = **3s**). Tất cả `≤180s`, không treo/không lừa.
- **Mốc giữ chân:** L6 `<20s` (`-40°F` @ `0:10`, `19°F` @ `0:14`) ✅ · L24 `≤45s` (`FIRST_STEP` @ `0:25`, Round 1 @ `0:36`) ✅ · 38–60s không lộ trình/nguồn (cài L1 @ `0:43`) ✅ · L16 `ACTION_TIP` (`1:39` ≤3:00) ✅ · L22 `COMMENT_Q` (`3:23` trong 2:30–4:00) ✅ · L23 `ENDING_FROM` (`39 từ ≈ 14,2s` ≤20s) ✅.
[NÊN SỬA] Mục 4 · @11:25 (cuối Round 7, ngay trước `ENDING_FROM`) · `P9.S2` vừa nói `"Run that two-minute zone check tonight, match two synced cultivars, and that's it"`, ngay sau đó `P10.S1` (`@11:30`) lặp lại `"So check your zone tonight and pick one solid pair"` — trùng ý và làm `"and that's it"` thành kết giả (L23).
   Before: "Run that two-minute zone check tonight, match two synced cultivars, and that's it [C17, C18]."
   After:  "Match two synced cultivars if your cold zone's a fit [C17, C18]."
[GỢI Ý] Mục 4 · @1:32 (Round 1) & @2:38–3:20 (Round 2) · `@1:32` lặp lại `"nineteen degrees"` ngay sau `"seventeen- to twenty-degree"` (`@1:24`) và `"nineteen-degree"` (`@0:14`); Round 2 dồn 8 cụm số+đơn vị trong 122 từ (`4–6 ft`, `3–4 yrs`, `25%`, `30/50 yrs`, `5–15 lbs`, `$13–$30`, `$26–$60` — không vi phạm L18 đọc lại bảng, nhưng hơi dày cho khán giả TV 60–80 tuổi, nên để đồ họa gánh bớt).
Đã soi: Toàn bộ `vung-da-sua.md` + 1 câu trước/sau về giữ chân, L16/L22/L23/L24/L27 — danh sách lỗi ở trên.

## 5. Chấm phần mở (0–60s) — 7 tiêu chí × 5 = 32/35
1. **Câu hỏi / loop <10s (4/5):** `"Forget raspberries? Calling any berry ten times better is a bold claim, folks — so don't take it on faith. Put it on the scoreboard."` (`@0:00–0:09`) — mở thách thức tốt, loop cụ thể (`lawn fight`) đặt ở `@0:43`.
2. **Bằng chứng / con số <20s (5/5):** `"shrugs off forty below zero in winter, and come spring, its blossoms can handle a nineteen-degree frost"` (`@0:10–0:17`, C01/C02).
3. **Trả lời lời hứa trong 60s (4/5):** Lộ tên `"It's called honeyberry — also known as haskap"` (`@0:25`) và vào `"Round One: extreme cold"` (`@0:36`), phần `"Nobody Grows It"` giải ở Round 3 (`@3:43`).
4. **Dựng được bằng footage thật/đồ hoạ (5/5):** Tuyết `-40°F`, hoa `19°F`, bản đồ 16 bang Wineberry, bảng điểm 7 vòng đều quay/dựng sạch.
5. **Đúng Claim Ledger (4/5):** Khớp C01, C02, C07, C09, C21–C23, C26; trừ việc disclaimer `Lonicera caerulea` chạm mốc `0:30` (`@0:30–0:35`) và `"specialty nurseries"` suy nhẹ từ C09.
6. **Đúng giọng kênh (5/5):** Rút gọn tự nhiên (`don't`, `isn't`, `It's`, `you'll`, `We're`, `you've`), ấm áp (`folks`, `Fair warning`), không nhãn tuổi (L9).
7. **Khác góc đối thủ (5/5):** Loại thẳng `"invasive Japanese wineberry"` (`@0:17`), chọn bảng điểm `"seven honest rounds"` (`@0:35`), né bẫy âm mưu/chữa bệnh.
Đã soi: Phần mở `0–60s` (`P1.S1–P2.S2`) theo đủ 7 tiêu chí — đạt 32/35 (1 lỗi chạm mốc `0:30` đã nêu ở Mục 2).

## 6. Cảnh báo cho người dựng (vùng sửa + 1 câu trước/sau)
- **Hook `@0:17–0:35`:** Tuyệt đối KHÔNG ghép cảnh Wineberry hay kim ngân quả đỏ khi đọc `"It's called honeyberry"`; dán badge ❌ `Invasive (16 states)` cho Wineberry và ✅ `Labeled Lonicera caerulea` cho honeyberry.
- **Thẻ nguồn (L14/L19):** Bắt buộc chèn source card ở `@1:20–1:39` (`NDSU · Utah State · UW-Madison 2025`), `@3:09` (`One Green World · Dec 14, 2026`), `@6:44–7:18` (`USask · UMN · NDSU · Montana State 15° Brix`), `@9:46–10:18` (`Iowa State · UW-Madison · UMN · Utah State`).
- **Round 5 `@6:34` & Round 6 `@8:49`:** Quả tuần 5 phải hiện màu xanh tím sẫm (tránh nhầm quả xanh non); `@8:49` bắt buộc hiện đúng bảng `Aurora + Honey Bee ✅ / Boreal Beast + Boreal Blizzard|Beauty ✅ / Aurora + Boreal Blizzard|Beauty ❌`.
- **Round 7 `@10:53–11:18`:** Quả đỏ/cam Amur & Tatarian phải gắn nhãn ❌ `DO NOT EAT`, **cấm** cảnh thú cưng/trẻ em chạm hoặc ăn quả; kèm thẻ `NC State Plant Toolbox` & `UMN/MDA`.
Đã soi: Toàn bộ chỉ dẫn hình ảnh trong vùng sửa + câu kề — danh sách cảnh báo ở trên.

## 7. Chung chung & lệch góc (L30–L31 🧪)
- **3 lỗ hổng `the-goc.md`:** ① Lấp đủ — Wineberry/kim ngân độc ở `@0:17–0:35` & `@10:36–11:18`; ② Bẫy 2–3 tuần + Aurora/Boreal Blizzard + Texas Zone 8b ở `@6:44–8:02` & `@10:06–10:18`; ③ Bảng điểm 7 vòng + cặp thụ phấn + toán 30–50 năm / `$26–$60` ở `@2:55–3:20` & `@8:49–9:15`.
- **Ý đối thủ đã nói (`≤60s`) & Trục chính:** Lịch sử Maxine Thompson/Bob Bors chỉ ~14s (`@4:11–4:24`), toàn bài bám chặt bảng điểm 7 vòng 4–2 + Veto. **T1/T2:** các đoạn sửa đều neo tên giống, độ pH, Brix, giá và vùng Zone cụ thể.
Đã soi: Toàn bộ `vung-da-sua.md` + 1 câu trước/sau đối chiếu `the-goc.md` — không thấy lỗi.

---
**Hook: 32/35** · **Monetization Risk Score: 9/10** · **3 điểm mạnh nhất:** (1) Bảng điểm 7 vòng trung thực (chấm 4–2 + Veto Zone 8b & lưới chim) xóa sạch thiên vị `10x Better`; (2) Đối trọng YMYL & sinh thái sắc bén (loại Wineberry 16 bang, cảnh báo quả đỏ Amur/Tatarian & lỗ hổng ASPCA); (3) Giá trị biên tập riêng dày (bẫy hái non tuần 5 vs 6–7, bảng ghép cặp USask, toán 30 năm `$26–$60`). · **Kết luận: ĐẠT CÓ SỬA** (sửa 1 CHẶN ở `@5:11` + 3 NÊN SỬA ở `@0:17–0:35`, `@6:56`, `@11:25` là sạch cổng).
