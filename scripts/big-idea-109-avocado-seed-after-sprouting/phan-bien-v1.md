# Phản biện vòng 1 — Sổ Nhận / Bác (`big-idea-109-avocado-seed-after-sprouting`)

> **Ngày:** 2026-12-15 · **3 người phản biện độc lập (ngữ cảnh mới, thư mục cách ly `phan-bien-v1/`):**
> - **R1 (Script & Retention Critic):** Hook **30/35** · 3 CHẶN · 7 NÊN SỬA · ĐẠT CÓ SỬA
> - **R2 (Fact & Compliance Auditor):** Compliance Safety **8/10 (REVISE)** · 2 CHẶN · 3 NÊN SỬA · KHÔNG ĐẠT
> - **R3 (Packaging Critic):** Title ↔ 60s **8.5/10** · PA1 **9.5/10** · PA2 **7.0/10** · ĐẠT CÓ SỬA

## Sổ Quyết Định Biên Tập (D1–D11)

| Mã | Nguồn | Mức | Vấn đề | Quyết định | Cách sửa đã áp dụng |
|---|---|---|---|---|---|
| **D1** | R1, R2 | **CHẶN** | P16 & LOOP #3 viết *"one part of this indoor tree carries a toxin"* (sai phạm vi C27 — mọi bộ phận đều chứa persin, lá độc nhất) và P19 YMYL bị đặt sau câu đóng *"That's it."* ở P18 | **NHẬN** | Sửa P16 & LOOP #3 thành *"every part of this indoor tree — especially those leaves — carries a toxin..."*; đưa trọn beat **Pet Safety (`C27`)** lên **trước** phần tóm tắt 3 triệu chứng (đóng Loop #3 sau ~60s ngay sau phần Q&A ra trái). |
| **D2** | R1, R2 | **CHẶN** | P02 thêm *"over and over before seeing why things went sideways"* không có trong trích dẫn C28 ở ledger | **NHẬN** | Sửa sát nguyên văn C28: *"one viewer wrote they'd started in water, moved into soil, and finally saw what happened [C28]."* |
| **D3** | R1, R2, R3 | **NÊN SỬA** | Câu mở 25 từ hơi dài khiến mốc sốc `10x` lấn qua ~20s; C01 thiếu *"with great drainage"*; 60s đầu chưa có cụm keyword `"growing avocado from seed"`; P11 dùng `"twice as hard"` gần `"ten times higher"` | **NHẬN** | Nén câu mở còn 16 từ; chèn `"when growing avocado from seed"` + `"tolerates salt levels ten times lower than one in a bright greenhouse with great drainage"` để mốc `10x` rơi chắc ở ~14–18s (L6); sửa P11 bỏ `"twice as hard"`. |
| **D4** | R1 | **NÊN SỬA** | P02 gộp C03 (*in the ground*) trực tiếp thành đối chiếu với ly nước | **NHẬN** | Tách rõ phạm vi C02 (đất tơi nhanh hơn nước) & C03 (ổn định rễ/thân sớm trong đất). |
| **D5** | R1, R2 | **NÊN SỬA** | P09 mâu thuẫn `"every couple days"` vs `"daily sips"` | **NHẬN** | Thống nhất thành `"those shallow sips actually burn the leaf tips faster [C16]"` (và cập nhật header `LOOP`). |
| **D6** | R1 | **NÊN SỬA** | P14 thiếu `degrees Fahrenheit` và gộp `24–30°F` chưa tách giống Guatemalan vs Mexican theo C24 | **NHẬN** | Ghi rõ `under eighty degrees Fahrenheit [C23]`, Guatemalan `twenty-seven to thirty degrees Fahrenheit`, Mexican `twenty-four to twenty-six degrees [C24]`. |
| **D7** | R1 | **NÊN SỬA** | Cụm TTS khó đọc (`months's`, `underneath's`, `roots'll`) + lặp cụm `"keep most of its green leaves intact"` ×2 ở P15 + cụm chung `"veterinary references"` ở P19 | **NHẬN** | Đổi thành `"months is plenty"`, `"soil's soaking wet underneath"`, `"you'll snap those fine feeder roots right off"`, đổi vế 2 P15 thành `"don't strip the green canopy it needs to grow"`, ghi rõ `"Merck's Veterinary Manual"`. |
| **D8** | R1 | **NÊN SỬA** | P05 mở đầu hơi chung (`"Plenty of indoor plants"`, T1) và P18 kết hơi sáo (`"That's it."`) | **NHẬN** | Neo P05 thẳng vào rễ bơ ăn nông 6 inch (`C04`); đổi câu chốt P18 thành `"Match what your leaves are showing, and you'll fix the right problem first"` (tránh overclaim X2). |
| **D9** | R1 | **NÊN SỬA** | L23 kết bài sát 20s và lặp `"tonight"` / `"check"` giữa P20–P21 | **NHẬN** | Giữ nguyên callback `ACTION_TIP` trước `ENDING_FROM` để đạt L16, rút gọn `ENDING_FROM` còn **39 từ (~14s @165 wpm / ~16.7s @140 wpm)**, xóa lặp chữ. |
| **D10** | R3 | **NÊN SỬA** | Thumbnail PA2 (`TALL & DROOPY?` / `4 INDOOR FIXES`) trùng số `"4"` với Title A và `"TALL"` chưa bám ledger-60s | **NHẬN** | Đổi PA2 sang **`DROOPY IN WET SOIL?` / `ROOTS NEED AIR`** (4 từ / 3 từ, 0 trùng title, khớp 100% C13 & C04). |
| **D11** | R2 | **GỢI Ý** | P07 `"dark brown and brittle"` hơi chi tiết hơn nguyên văn C12 (*"darkening and destroying"*) và P19 chuẩn xác Merck/ASPCA (*"fatal toxicity"*, *"cardiovascular damage"*, *"relatively resistant"*) | **NHẬN** | Chuẩn hóa sát nguyên văn UC IPM (`C12`), Merck & ASPCA (`C27`). |

> Toàn bộ 11/11 điểm nhận đã được áp vào `script.draft-markers.md`, `script.md` và `thumbnail-prompts.md` trước khi chạy `gate.py --nhan sau-phan-bien-v1` và vòng 2 (`phan-bien-v2/`).
