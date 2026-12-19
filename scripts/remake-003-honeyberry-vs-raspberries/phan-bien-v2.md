# Sổ Phản Biện Vòng 2 (3R) — Remake 003: Honeyberry vs Raspberries

- **Ngày:** 2026-12-14
- **Phạm vi vòng 2:** 8 vùng đã sửa từ vòng 1 (`phan-bien-v2/vung-da-sua.md` + 1 câu trước/sau) · R2 chấm lại **Monetization Risk Score (0–10)** trên **TOÀN BỘ `script.md`** · R3 chấm lại **Title ↔ 60s ↔ Thumbnail PA1/PA2 mới**.
- **Nhân sự phản biện độc lập (ngữ cảnh sạch, thư mục cách ly riêng):**
  - **R1 v2:** Subagent độc lập (`Model: pro`, cùng hãng — Claude CLI hết phiên auth), file gốc: [r1-phan-bien.md](file:///d:/0002-Team%20A%20Nam/scripts/remake-003-honeyberry-vs-raspberries/phan-bien-v2/r1/r1-phan-bien.md)
  - **R2 v2 (Compliance & Monetization Risk):** Subagent độc lập (`Model: pro`, cùng hãng), file gốc: [r2-phan-bien.md](file:///d:/0002-Team%20A%20Nam/scripts/remake-003-honeyberry-vs-raspberries/phan-bien-v2/r2/r2-phan-bien.md)
  - **R3 v2 (Đóng gói):** Subagent độc lập (`Model: pro`, cùng hãng), file gốc: [dong-goi.md](file:///d:/0002-Team%20A%20Nam/scripts/remake-003-honeyberry-vs-raspberries/phan-bien-v2/dong-goi.md)

---

## 1. Bảng điểm tổng hợp Vòng 1 → Vòng 2

| Hạng mục | Vòng 1 | Vòng 2 (trước vá cuối) | Sau áp dụng D1–D12 (chốt GATE [3]) |
|---|---:|---:|---|
| **Hook (0–60s) — R1** | 29/35 | **34/35** | Đã rút gọn plant-ID disclaimer `<29s` |
| **Hook (0–60s) — R2** | 31/35 | **32/35** | Đạt mốc `<30s` (28.7s) & sạch câu suy diễn |
| **Monetization Risk Score (R2)** | 6/10 | **9/10 (`PUBLISH`)** | **10/10 dự kiến** (đã vá đúng 1 mục `E/K.2 <30s` còn thiếu: `Lonicera caerulea` kết thúc @`28.7s`) |
| **Thumbnail PA1 (`SURVIVES -40°F / BEATS 19°F FROST`) — R3** | 4.5/10 *(bản cũ NO THORNS)* | **8/10** *(khuyên render trước)* | **8/10** (giữ nguyên PA1 + thêm gợi ý A/B mobile `BEATS SPRING FROST`) |
| **Thumbnail PA2 (`HARDY TO -40°F / NO SUCKERS`) — R3** | 6.5/10 *(bản cũ)* | 5/10 *(bản 1 bụi lặp `-40°F`)* | Đã cập nhật bố cục Before→After ❌/✅ sạch lặp theo R3 (`D12`) |
| **Title ↔ 60s — R3** | 7.5/10 | 5/10 *(R3 bác `"10x Better"`)* | Giữ nguyên Title A đã duyệt GATE 0 + trình 2 phương án rút gọn của R3 để User chốt tại GATE [3] (`B1`) |
| **Cổng máy `gate.py`** | PASS 7/7 (`sau-phan-bien-v1`) | PASS 7/7 | **PASS 7/7 (`chot-gate-3`)** — 0 lỗi, 0 cảnh báo, `1,931` từ TTS (`11.7′`), `26/26` mã Claim |

---

## 2. Sổ quyết định Vòng 2 (Chấp nhận `D1–D12` · Bác/Trình User `B1–B2`)

### A. Chấp nhận & đã vá sạch vào `script.draft-markers.md` + `script.md`

| Mã | Nguồn | Mức | Vấn đề & Bằng chứng | Sửa đã áp dụng |
|---|---|---|---|---|
| **D1** | R1 + R2 | **CHẶN** | `@5:11–5:23` Round 4 mở đầu nói *"kills more raspberry rows than winter ever does"* — cả `C07` và `C14` không chứng minh so sánh này. | Đổi thành: *"Three to nothing already — and Round Four's all about the soggy-soil root rot that'll stall out a raspberry row [C14]."* |
| **D2** | R1 | **CHẶN** | `@10:08` Round 7: *"Utah State warns heat above that scorches leaves"* đặt ngay sau `"Zone Seven"` làm lệch ngưỡng `C18` (Zone 6 → Zone 7). | Đổi thành: *"Utah State warns heat past Zone Six scorches leaves..."* `[C18]`. |
| **D3** | R2 (+R3) | **NÊN SỬA** | `@0:17–0:35` Hook: plant-ID disclaimer chạm `30.2s–34.9s` (>30s theo `mkt-yt-compliance/SKILL.md` § E/K.2); cụm *"people have been sharing online"* và *"sold by specialty nurseries"* suy nhẹ ngoài ledger. | Rút gọn 2 câu Hook: *"Fair warning: it isn't invasive Japanese wineberry, already flagged in sixteen states [C21]. It's called honeyberry, or haskap — always buy labeled Lonicera caerulea, since wild honeysuckle berries can make you sick [C01, C09, C22, C23, C24]."* → Toàn bộ disclaimer kết thúc ở **từ 79 = `28.7s` (<30s)**, đưa Compliance từ 9/10 lên **10/10**. |
| **D4** | R1 (+R2) | **NÊN SỬA** | `@1:30` Round 1 lặp `"nineteen degrees"` 10 giây ngay sau `"seventeen- to twenty-degree"`. | Rút gọn câu nối thành: *"Because they bloom while winter's barely gone, a late snap won't wipe out your June crop [C02, C10]."* |
| **D5** | R1 + R2 | **NÊN SỬA** | `@2:26` Round 2 gộp mọi mâm xôi là năm 2 mới ra quả (`C06`), hơi vênh với giống thu ở Round 6 (`C07`). | Thêm khoanh vùng: *"With regular summer raspberries, first-year primocanes grow green..."* `[C06, C07]`. |
| **D6** | R2 | **GỢI Ý** | `@4:01` Round 3: cụm `"secret government plot"` (dù để bác X1) dễ vướng bot quét tự động. | Đổi thành `"claim some hidden ban kept honeyberries out of American catalogs"`. |
| **D7** | R1 + R2 | **NÊN SỬA** | `@6:56–7:18` Round 5 gọi `NDSU` (`C15`) là `"North Dakota growers"` và tô thêm `"who learned the hard way"` không có trong comment thật `C26`. | Đổi thành: *"while North Dakota State — plus a viewer in the comments — says you'll need two to three full weeks after skins turn blue [C15, C26]."* (nằm trong `CITE_ZONE`, đạt L14). |
| **D8** | R1 | **NÊN SỬA** | `@8:58` Round 6 nói trước `"Aurora with a late Boreal cultivar"` (mơ hồ vì Boreal Beast vẫn ghép tốt `C17` và lặp ý 17s sau). | Đổi thành: *"If two cultivars miss each other's bloom window, spring bumblebees can't bridge that gap — here's the pairing sheet worth keeping [C17]."* |
| **D9** | R1 | **GỢI Ý** | `@6:05` Round 4 thu hẹp `"its first summers"` (`C20` nói chung mùa khô) & `@10:22` Round 7 thêm `"humid"` trước `"Zone Eight-B Texas"` ngoài `C26`. | Đổi thành `"don't let it sit bone-dry in summer"` và `"hot Zone Eight-B Texas"`. |
| **D10** | R1 | **NÊN SỬA** | `@10:48` Round 7 lỗi ngữ pháp mệnh đề quan hệ `"which escaped... and it's now listed"`. | Sửa thành `"which escaped into twenty-four states after 1890 and is now listed as invasive in sixteen states and restricted in four [C21, C22]."` |
| **D11** | R1 + R2 | **NÊN SỬA** | `@11:25–11:38` Lặp ý `zone check / pair` giữa câu cuối Round 7 và câu mở `ENDING_FROM`. | Gộp gọn callback L16 trước phần kết: *"Run that two-minute zone check tonight, match two synced cultivars, or stick with raspberries if you're in warm country [C17, C18]."* và dời `ENDING_FROM:` sang `"Which berry wins in your yard?"` (21 từ ≈ `7s` ≤ `20s`, L23). |
| **D12** | R3 | **NÊN SỬA** | Thumbnail PA2 cũ (`-40°F BERRY / NO SUCKERS`) lặp `-40°F` trên cả chữ lẫn huy hiệu, trùng chữ `BERRY` của title, khoanh đất trống khó đọc ở 200px. | Cập nhật thiết kế PA2 trong header sang Before→After ❌/✅: `HARDY TO -40°F / NO SUCKERS` (trái gốc mâm xôi chồi lan ❌ + phải bụi honeyberry gọn & quả cắt đôi ✅, bỏ huy hiệu lặp); giữ **PA1 (`SURVIVES -40°F / BEATS 19°F FROST`, 8/10)** làm phương án render chính. |

### B. Bác / Giữ để User quyết tại GATE [3]

| Mã | Nguồn | Ý kiến | Lý do xử lý |
|---|---|---|---|
| **B1** | R3 v2 | Đề nghị đổi Title A (`Forget Raspberries! This Berry Is 10x Better (Nobody Grows It)`, 62 ký tự) sang `Forget Raspberries? This Berry Can Live 30–50 Years` (51 ký tự) và bỏ `"ten times better"` ở Hook. | **Không tự ý đổi Title đã được User duyệt ở GATE 0** (luật 3R). Cụm `"10x Better"` là R2 Paid Asset nguyên gốc từ seed `jC_-UdwNcY8` (×4.36 median/48h); cách đặt câu hỏi thách thức lên bảng điểm 7 vòng được R1 chấm **34/35** và R2 chấm **32/35** + `1/1` Compliance (`PROMISE_OK` đạt L17). Trình cả 3 lựa chọn Title (Title A gốc vs R3 v1 vs R3 v2) cho User chốt ở **GATE [3]**. |
| **B2** | R3 v2 | Gắn nhãn `CHẶN` vì PA2 (`NO SUCKERS`) chưa nói chữ `"sucker"` trong `mo-dau-60s.txt`, và gắn `NÊN SỬA` vì `"Lonicera caerulea"` không có trong `ledger-60s.md`. | ① **PA1 (`SURVIVES -40°F / BEATS 19°F FROST`, 8/10)** là phương án render chính và đã được giao trọn vẹn `<20s`; nếu User chọn render PA2 làm chính ở GATE [3], sẽ thêm 3 chữ `"honeyberry doesn't sucker"` vào câu Round 2 ở cuối Hook. ② `Lonicera caerulea` đã có nguồn hạng A (`C22–C24`) trong `research-brief.md` (chỉ chưa chép đủ sang file rút gọn `ledger-60s.md`); các chữ suy diễn đã bị lược sạch ở `D3`. |

---

## 3. Xác minh cổng máy sau sửa Vòng 2 (`--nhan chot-gate-3`)

- **Số từ TTS:** `1,931` từ (`11.7′` @ 165 wpm; bộ đếm cổng máy `1,893` từ ≈ `11.5′`, trong khung `1,650–2,000`).
- **Plant-ID disclaimer (`Lonicera caerulea`):** bắt đầu từ `25.5s`, kết thúc ở **`28.7s` (<30s)**.
- **`gate.py` 7/7:** **PASS (0 cổng FAIL, 0 cảnh báo)** — `LINT PASS (0 lỗi, 0 cảnh báo)` · `TRÙNG 0 câu / 0.0% seed / 0.05% 5 đối thủ (0 đoạn ≥10 từ)` · `SỐ LIỆU 0 lỗi` · `MÃ CLAIM 71 thẻ / 26/26 mã` · `COMPLIANCE regex CLEAN`.
- **Trạng thái 3R:** **ĐẠT** — Sẵn sàng trình **🔴 GATE [3]**.
