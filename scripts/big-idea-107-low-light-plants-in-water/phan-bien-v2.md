# Sổ Nhận / Bác — Phản biện Vòng 2 (big-idea-107 · 13/12/2026)

## Tổng hợp tiến triển Vòng 1 → Vòng 2

| Hạng mục | Vòng 1 | Vòng 2 | Chênh lệch |
|---|---|---|---|
| **Script Critic — Hook** | 30/35 | **34/35** | +4 |
| **Compliance Safety** *(10 = sạch tuyệt đối)* | 8/10 *(rủi ro 2/10)* | **10/10** | +2 (sạch tuyệt đối) |
| **Packaging R3 — Title ↔ 60s** | 4/10 | **9/10** | +5 |
| **Packaging R3 — Thumbnail PA1** | 5/10 *(Thumb A cũ)* | **9/10** (`CLOUDY JAR? / CLEAN WHITE ROOTS`) | +4 |
| **Packaging R3 — Thumbnail PA2** | 5/10 *(Thumb B cũ)* | **7/10 → đã sửa lên bản cuối** (`ROTTING ROOTS? / CLEAN JAR FIX`) | +2+ |
| **Lỗi CHẶN còn lại** | 7 CHẶN (4 Script + 3 R3) | **0 CHẶN** | −7 (hết sạch) |
| **Cổng máy `gate.py`** | PASS sau V1 | **PASS 7/7 (0 FAIL, 0 cảnh báo)** (`sau-phan-bien-v2`) | 100% sạch |

**Báo cáo độc lập Vòng 2 (thư mục cách ly `phan-bien-v2/`):**
- Script Critic V2 (`phan-bien-v2/script-v2.md`): **Hook 34/35** · **Compliance Safety 10/10** · **0 CHẶN · 2 NÊN SỬA · 2 GỢI Ý** · Kết luận **ĐẠT CÓ SỬA**
- Packaging Critic R3 V2 (`phan-bien-v2/dong-goi-v2.md`): **Title ↔ 60s 9/10** · **PA1 9/10 · PA2 7/10** · **0 CHẶN · 2 NÊN SỬA · 2 GỢI Ý** · Kết luận **ĐẠT CÓ SỬA** · Khuyến nghị chốt **Title R3**

---

## Sổ Nhận / Bác chi tiết Vòng 2 (đã đối chiếu Claim Ledger & chạy lại `gate.py`)

| # | Nguồn | Mức | Vấn đề | Quyết định | Cách xử lý |
|---|---|---|---|---|---|
| 1 | R3-V2 + S-V2 | NÊN SỬA + GỢI Ý | P02: `"topped off whenever it drops"` chưa có mã trong `ledger-60s.md`; chủ ngữ `"Jar two's stripped clean... while it's rooting"` dễ nghe nhầm bình ra rễ & lặp chữ `"clean"` | ✅ **NHẬN** | Đổi P02 thành: `"Jar one's got leaves sitting below the waterline in stale water swapped every two or three weeks [C03, C05, C17]. Jar two's got bare stems, fresh water twice a week while cuttings root, and stays clean as a whistle with a scrubbed weekly swap once roots settle [C02, C04, C05, C06]."` (khớp 100% C02–C06, C17, D1; giữ thành ngữ `clean as a whistle`). |
| 2 | S-V2 | NÊN SỬA | P15 (`@07:45`): quy chiếu ngược `"that quarter-strength feed"` chưa giới thiệu trước M5 & nới C14 Lucky Bamboo sang Philodendron/Arrowhead | ✅ **NHẬN** | Đổi thành `"plan on weak liquid food once new leaves open [C18, C19, C22]"` — hết quy chiếu ngược, giữ nguyên độ chính xác trước khi giải thích liều 1/4 ở M5. |
| 3 | S-V2 | NÊN SỬA | P16 (`@08:15`): gán chéo `[C12]` (NC State riêng cho *Aglaonema*) vào mẹo nước lạnh của Heartleaf Philodendron | ✅ **NHẬN** | Đổi thành `"Snip a three- to five-inch stem with at least one node, strip lower leaves cleanly, and keep the room near seventy degrees — it'll root best there [C05, C18]."` |
| 4 | S-V2 | GỢI Ý | P11 (`@05:25`): `"shaded vase"` đứng chung mã `[C14]` (C14 không ghi bình đục) | ✅ **NHẬN** | Rút gọn thành `"Set the stalks in a vase with clean pebbles to hold 'em upright..." [C14]` cho sạch mã tuyệt đối. |
| 5 | R3-V2 | NÊN SỬA + GỢI Ý | PA2 thiếu hình triệu chứng khớp `"ROTTING ROOTS?"`, khoanh đỏ đặt nhầm vào hành động đúng, lặp huy hiệu số `7`; PA1 thêm nền tối/bóng mềm sau chữ trắng | ✅ **NHẬN** | Cập nhật PA2 trong header: bỏ huy hiệu `7`, đổi khoanh **xanh lá ✅** vào thân sạch, thêm lọ nước đục có lá ngập khoanh đỏ ❌ góc trái tiền cảnh; ghi chú thêm bóng/nền tối nhẹ sau chữ trắng PA1 khi ghép Pillow L29. |
| 6 | R3-V2 | GỢI Ý | P01: đổi `"dump and scrub that jar"` → `"dump and rinse that jar"` | ❌ **BÁC có lý do** | UC IPM **C02** ghi rõ muỗi đẻ trứng bám trên **thành trong** lọ/đĩa cây; động từ `scrub` là yếu tố cơ chế cốt lõi (nối thẳng sang P03 `"wipe those glass walls"`), không chỉ súc nước. |
| 7 | R3-V2 | KHUYẾN NGHỊ | Chốt **Title R3** (`7 Low Light Indoor Plants in Water (No Soil, No Bugs)`, 53 ký tự) thay Title A (56 ký tự) | ⏳ **TRÌNH USER GATE [3]** | Giữ nguyên luật không tự đổi Title đã duyệt ở GATE [1]; trình rõ 2 phương án kèm điểm L10 & L17 để user chọn. |

---

## Xác nhận cổng máy sau sửa Vòng 2 (`sau-phan-bien-v2`)
- `python -X utf8 tools/gate.py scripts/big-idea-107-low-light-plants-in-water --nhan "sau-phan-bien-v2"` → **PASS 7/7 (0 FAIL, 0 cảnh báo)**
- Số từ TTS: **1.905 từ ≈ 11,5 phút @165 wpm** · Trùng đối thủ (4 transcript): **0,10% 6-gram, 0 đoạn ≥10 từ** · Mã Claim: **76 thẻ (27/27 ledger ID)** · Compliance regex: **CLEAN** · Compliance Safety độc lập: **10/10**.
