# Sổ Nhận / Bác — Phản biện Vòng 1 (big-idea-107 · 13/12/2026)

**Nguồn:**
- Script Critic Vòng 1 (`phan-bien-v1/script-critic.md`): **Hook 30/35** · **Rủi ro compliance 2/10** · Kết luận **ĐẠT CÓ SỬA** (4 CHẶN, 6 NÊN SỬA)
- Packaging Critic R3 Vòng 1 (`phan-bien-v1/dong-goi.md`): **Khớp Title ↔ 60s: 4/10** · **Thumb A 5/10 · B 5/10** · Kết luận **KHÔNG ĐẠT** (3 CHẶN, 3 NÊN SỬA)

| # | Nguồn | Mức | Vấn đề | Quyết định | Cách xử lý & kiểm L25 |
|---|---|---|---|---|---|
| 1 | R3 | CHẶN | 60s đầu vắng `"7 Low-Light Plants"` & `"No Soil"` (L3) | ✅ **NHẬN** | Mở đầu câu 1 nói thẳng `"seven low-light indoor plants in water with no soil"` (khớp cả Title A lẫn bản đề xuất có `"Indoor"`). |
| 2 | R3 | CHẶN | 60s đầu chốt cứng `"every seven days"` chạm D1 (UMD C04: 2 lần/tuần lúc ra rễ) | ✅ **NHẬN** | Sửa `FIRST_STEP` & P02: `"twice a week while cuttings root — or whenever it turns cloudy — and every seven days once roots settle"` `[C01, C02, C04, C05, C06]`. |
| 3 | R1 | CHẶN | P09 gộp nhầm Chinese Evergreen vào nhóm sống nước ≥1 năm chỉ cần bình sạch | ✅ **NHẬN** | Tách rõ: 2 cây có nguồn ≥1 năm (Lucky Bamboo, Pothos) + 1 cây bóng râm sâu cần bón loãng khi ra rễ `[C11, C12, C13, C14, C17]`. |
| 4 | R1 | CHẶN | `@0:30` `"zero sunlight... doesn't"` mâu thuẫn C08 (phòng đèn điện) & C12 | ✅ **NHẬN** | Đổi thành `"a pitch-dark room with zero light works for water plants — it doesn't"` `[C10]`. |
| 5 | R1 | CHẶN | `@2:45` hai câu `<50 fc` và `25–100 fc` xếp ngược gây tự mâu thuẫn | ✅ **NHẬN** | Gộp lại 1 câu thuận logic: `"Low light indoors runs twenty-five to one hundred foot-candles, and since very few plants hang on below fifty, a dark closet won't cut it"` `[C08, C10]`. |
| 6 | R1 | CHẶN | Mật độ tên trường L14 dày ở M2–M3 (`MSState` → `NC State` → `Arkansas` trong 34s; `Maryland` cách `ASPCA` 41s) | ✅ **NHẬN** | Bỏ 4 tên trường phi-YMYL ngoài `CITE_ZONE`, để thẻ nguồn màn hình gánh. |
| 7 | R1 | CHẶN | Kết bài gộp P25+P26 dài 28,7s > 20s (L23) | ✅ **NHẬN** | Nén P25 thành 1 câu ngắn gọn gọi lại `ACTION_TIP` (`strip every leaf below the waterline` cho L16), nén phần `ENDING_FROM` còn ≤42 từ (~15s). |
| 8 | R3 | CHẶN | Thumb A `"7 SHADE PLANTS / CLEAN WATER · 7 DAYS"` chạm D1 & lặp chữ | ✅ **NHẬN** | Nâng cấp concept thumbnail sang **PA1 (`CLOUDY JAR?` / `CLEAN WHITE ROOTS`, Before→After ❌/✅)** + PA2 (`ROTTING ROOTS?` / `CLEAN JAR FIX`). |
| 9 | R1 | NÊN SỬA | `"at least two leaves"` (C12) ngoài nguồn · `"they'll hatch"` nói quá C01 · Spider Plant thiếu ánh sáng & trộn mốc · M3 `"root fast"` / `"multi-year permanence"` · Philodendron nước 70°F → phòng 70°F | ✅ **NHẬN** | Sửa đủ 5 điểm theo đúng Claim Ledger `[C01, C05, C08, C09, C12, C14, C18, C19, C20, C25, C26]`. |
| 10 | R1 | NÊN SỬA | Bổ sung disclaimer YMYL (gọi thú y / ASPCA Poison Control) & lưu ý C25 ăn nhiều lá Spider Plant vẫn nhẹ bụng | ✅ **NHẬN có chỉnh** | Bổ sung đầy đủ disclaimer; **điều chỉnh nhỏ theo L25/gate:** giữ `"on the ASPCA safe list for cats and dogs"` thay vì `"non-toxic to cats and dogs"` vì `compliance_scan.py` bắt substring `toxic to cat`. |
| 11 | R3 | NÊN SỬA | P02 có bình gốm/bọc giấy chưa có mã ledger | ✅ **NHẬN** | P02 tập trung biến có mã T1 (`leaves below waterline`, `twice a week / weekly`); giữ mẹo tránh nắng trực tiếp (C14/C19) & mẹo bọc/che bình ở P04 không gán tên trường. |
| 12 | R3 | NÊN SỬA | Title A thiếu chữ `"Indoor"` so với exact keyword `low light indoor plants` (8.265/th) | ⏳ **TRÌNH USER** | Không tự ý đổi Title A đã duyệt ở GATE [1]; đưa thành **đề xuất nâng cấp tùy chọn** tại GATE [3] (`7 Low Light Indoor Plants in Water (No Soil, No Bugs)`, 53 ký tự). |
| 13 | R1 | GỢI Ý | Đổi `"I'll show you"` → `"we'll walk through"`, `"dead wrong"` → `"just plain wrong"`, Peace Lily `"keep the leaves out of the water"` (C05) + `"Now, here's why..."`, M5 `"dump it out, wash the jar, and refill with fresh water"` | ✅ **NHẬN** | Áp dụng trọn gói. |
