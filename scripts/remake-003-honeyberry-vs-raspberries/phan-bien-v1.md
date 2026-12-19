# Sổ phản biện — remake-003-honeyberry-vs-raspberries · vòng 1

> Bước 3R (14/12/2026). Lọc bằng bằng chứng (Claim Ledger `C01–C26`, ACTIVE RULES, `gate.py`).

## Nguồn
| Người phản biện | Model | Thư mục cách ly | Kết luận | Hook /35 | Điểm khác |
|---|---|---|---|---|---|
| R1 (ngữ cảnh mới · *cùng hãng — Claude CLI hết phiên auth*) | Gemini Pro | `phan-bien-v1/r1/` | ĐẠT CÓ SỬA | **29/35** | 7 CHẶN · 11 NÊN SỬA · 1 GỢI Ý |
| R2 (ngữ cảnh mới + Compliance Score) | Gemini Pro | `phan-bien-v1/r2/` | ĐẠT CÓ SỬA | **31/35** | **Compliance 6/10** (4 CHẶN · 14 NÊN SỬA · 2 GỢI Ý) |
| R3 (Đóng gói — L25) | Gemini Pro | `phan-bien-v1/dong-goi/` | ĐẠT CÓ SỬA | — | **Title↔60s 7.5/10** · **Thumb A 4.5/10 · B 6.5/10** (2 CHẶN · 2 NÊN SỬA · 1 GỢI Ý) |

Bản gốc: `phan-bien-v1/r1/r1-phan-bien.md` · `phan-bien-v1/r2/r2-phan-bien.md` · `phan-bien-v1/dong-goi.md`

## ✅ Đã nhận → danh sách quyết định biên tập (`D1–D16`)
| # | Mức | Từ | Vị trí gốc | Quyết định sửa | Căn cứ |
|---|---|---|---|---|---|
| D1 | CHẶN | Cả hai (R1, R2) | `@6:27` `"half of first-time growers"` | Bỏ thống kê `"half"` → `"the one mistake that's got first-time growers spitting out their very first berry [C15]"` | C15 · Compliance #5 |
| D2 | CHẶN | Cả hai (R1, R2) | `@10:30` `"thornless upright blackberry"` + `Pick` lệch `CITE_ZONE` | Đổi thành `"You're better off picking a berry built for warm summers instead [C18]."` + khớp `CITE_ZONE: .. warm summers instead` | C18 · L14 |
| D3 | CHẶN | Cả hai (R1, R2) | `@11:17–11:42` Beat YMYL thiếu pet/trẻ em & quả cam & `"genus"` | Đổi `"shares a family"` → `"shares the Lonicera genus"`, thêm cảnh báo không có dữ liệu ASPCA nên giữ trẻ em/chó/mèo tránh xa quả đỏ hoặc cam dại | C22–C24 · E.4 · Compliance #3 |
| D4 | CHẶN | Cả hai (R1, R2) | `@0:48` `"warm March week... April freeze blackens the tips"` | Bỏ March/April → `"watched a false spring push early buds out before a cold snap kills cane tips back [C07, C26]"` | C07 · C26 |
| D5 | CHẶN | Cả hai (R1, R2) | `@4:10–4:45` 3 tên nguồn trong 35s ngoài `CITE_ZONE` | Bỏ `"Oregon State"` bằng giọng (để trên thẻ nguồn màn hình), giữ `"retired researcher Maxine Thompson"` | C11 · L14 |
| D6 | CHẶN | R2, R3 | `@0:09` thiếu hedging (`can`), `@0:25` `"it's legal"` quá phạm vi MN & thiếu disclaimer ID quả <30s | Sửa `@0:09` `"can handle a nineteen-degree frost and still set fruit [C01, C02]"`; sửa `@0:25` `"a hardy bush sold by specialty nurseries, though you'll always want labeled Lonicera caerulea plants rather than wild honeysuckle berries [C01, C09, C22, C23]"` (0 tên trường <45s!) | C01, C02, C09, C22, C23 · Compliance #2, #8 |
| D7 | CHẶN | R1 | `@9:55–10:30` L18 dồn 8 cụm Zone trong 35s | Rút gọn còn 4 mốc chính trong `CITE_ZONE 2` | C18 · L18 |
| D8 | NÊN SỬA | R1, R2, R3 | `@2:23–3:16` Round 2: `"blight"`, `"heavy gloves"`, `"thorn-free"`, thiếu `"up to 30 years"`, `"Online American nurseries"`, L18 dồn số | Đổi `disease`, bỏ `heavy gloves`/`thorn-free`, thêm `up to thirty years`, đổi `One major US nursery`, chuyển số phụ `8–12 lb` sang GFX | C03–C06, C08, C09 · CR4 · L18 · Compliance #8 |
| D9 | NÊN SỬA | R1, R2 | `@1:12–1:25` Round 1: T1 `"in another league"`, `"pale yellow"`, `"won't wipe out"` chưa khoanh 19°F | Gắn trực tiếp `"tough as nails in Zone Two winters where unprotected raspberry tips die back"`, đổi `"early-spring blossoms"`, khoanh `"a spring frost down to nineteen degrees"` | C01, C02, C07, C18 · L31 · CR4 |
| D10 | NÊN SỬA | R1 | `@1:29` & `@11:38` thêm `"this winter"` / `"bare-root orders sell out"` ngoài ledger | Bỏ `"this winter"` & `"bare-root orders sell out"`, giữ `two-minute zone check` ở `@1:30` & gọi lại gọn trước Ending | C17, C18 · L16 |
| D11 | NÊN SỬA | R1, R2 | `@5:47–6:05` Round 4: `"sulfur bags"`, `"heavy yard loam"`, T1 `"Plenty of folks blame cold"` | Đổi thành `"soggy ground"`, `"damp yard ground"`, giải thích trực tiếp nhầm *Phytophthora* với hại lạnh | C07, C13, C14 · L31 |
| D12 | NÊN SỬA | R1, R2 | `@6:22–8:01` Round 5: L11 `"plenty of backyard commenters"`, câu mâm xôi thiếu mã, T1 `"Cultivar choice"`, L19 `"Lab checks showed"`, `"older Canadian"` | Sửa `"a commenter who learned the hard way"`, bỏ 2 câu mâm xôi ngoài ledger, gộp mốc tuần/15 Brix vào beat T1, bỏ `"Lab checks showed"`, đổi `"earlier Canadian types"` | C15, C16, C26 · L11 · L19 · L31 |
| D13 | NÊN SỬA | R1, R2 | `@8:49–8:58` Round 6: câu tự thụ phấn mâm xôi thiếu mã, T1 `"mismatched tags"` | Chỉ giữ câu `C07` (primocane ra trái thu năm 1), thay T1 bằng cặp `Aurora` vs `Boreal` + ong nghệ `C17` | C07, C17 · L31 |
| D14 | NÊN SỬA | R1 | `@11:00` `"and's now listed"` đọc TTS gượng | Sửa `"and it's now listed"` | TTS clean |
| D15 | NÊN SỬA | R1, R2 | Header `COMMENT_Q`, `CITE_ZONE 2`, `LOOP 3–4` | Đồng bộ chữ thường `what USDA zone...`, `.. warm summers instead`, trỏ `LOOP 3–4` đúng điểm trả đáp án | L22 · L14 · L27 |
| D16 | CHẶN | R3 | Thumbnail PA1 (`10X BETTER? / -40°F · NO THORNS`) & PA2 (`ZERO THORNS`) thiếu mã A trực tiếp & lặp chữ title | Cập nhật sang cặp PA1 (`SURVIVES -40°F / BEATS 19°F FROST`, Before→After ❌/✅) & PA2 (`-40°F BERRY / NO SUCKERS`) bám trọn `C01, C02, C05, C07` (trình user chốt lại ở GATE [3]) | C01, C02, C05, C07 · L29 · R5 |

## ❌ Đã bác (kèm lý do)
| # | Từ | Lỗi nêu | Vì sao bác (bằng chứng) | Báo nhầm lặp lại? |
|---|---|---|---|---|
| B1 | R2 | Phần kết dài 91 từ (33s > 20s L23) | `script_lint.py` đo từ `ENDING_FROM: So check your zone tonight` đến hết chỉ **39 từ / 15s (≤ 55 từ / 20s PASS)**; câu trước `ENDING_FROM` là câu chốt bảng điểm + L16 callback (đúng luật L23) | không |
| B2 | R1, R2 | `"pale yellow blossoms"` và `"in late winter"` không có nguồn | PDF gốc Utah State (`haskap-in-the-garden.pdf` tr.1–2) ghi nguyên văn *"cream to yellow colored blossoms"* và *"best time to prune is in late winter"*; chỉ thiếu trong bảng tóm tắt `research-brief.md` (vẫn lược bỏ để 100% khớp bảng tóm tắt) | không |
| B3 | R3 | Đề xuất đổi Title A (`62` → `45` ký tự `"Forget Raspberries! Is This Berry 10x Better?"`) | Title A (`62 ≤ 65` ký tự) giữ nguyên văn tài sản khoá R2 đã được user duyệt tại GATE 0; theo luật 3R không tự thay tiêu đề đã duyệt — giữ nguyên và trình lựa chọn rút gọn của R3 để user quyết ở GATE [3] | không |

## Hai bên bắt gì khác nhau
- **R1 bắt mà R2 không:** L18 dồn cụm số ở Round 2 & Round 7; `"One major US nursery"` (CR4 cho C09); lỗi TTS `"and's"`; câu mâm xôi thiếu mã ở Round 5.
- **R2 bắt mà R1 không:** Điểm Compliance Risk Score chi tiết (6/10 — chỉ ra thiếu disclaimer ID quả <30s & hedging `"can"` ở `@0:09` & `"up to"` ở `@3:02`); chữ hoa `Pick` làm hở đuôi `CITE_ZONE 2`.
- **R3 bắt riêng:** Chữ `"NO THORNS / ZERO THORNS"` trên Thumbnail chưa có trích dẫn `.edu` trực tiếp và `"10X BETTER?"` lặp tiêu đề.

## Sau khi sửa
- Người biên tập: áp đúng `D1–D16` một lượt đồng bộ vào `script.draft-markers.md` và `script.md`.
- `gate.py` sau sửa (`sau-phan-bien-v1`): **PASS 7/7 (0 cổng FAIL, 0 cảnh báo · 1.938 từ · LINT PASS 0 lỗi 0 cảnh báo · 56% rút gọn · 0.00% seed / 0.05% đối thủ · 26/26 mã Claim Ledger · COMPLIANCE CLEAN)**.
- Vùng đã sửa cho Vòng 2: `phan-bien-v2/vung-da-sua.md`.
