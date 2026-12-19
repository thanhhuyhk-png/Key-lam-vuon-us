# Phản biện độc lập Vòng 1 (3R-v1) — Episode #111

> **Episode:** `big-idea-111-what-to-plant-in-january-usda-zones`
> **Ngày chạy:** `2026-12-16` · **3 subagent độc lập (`research` read-only):** `R1-v1` (`b3ee99ff`), `R2-v1` (`e5207616`), `R3-v1` (`1ac2e3ce`).
> **Cổng máy trước 3R-v1 (`truoc-3r-v1`):** `7/7 PASS` (`0` FAIL, `0` cảnh báo cổng, `1.886` từ, `0.00%` trùng 6-gram đối thủ).

---

## 1. Tổng hợp điểm Vòng 1
| Vai trò | Điểm V1 | Kết luận V1 | Số điểm cần vá |
|---|---:|---|---|
| **R1-v1 — Script, Fact & Retention** | **6.8 / 10** | `PASS WITH REVISIONS` | 17 lỗi/điểm tối ưu (Loop #2 `179s` sát trần `180s`, độ dài `1.921` từ vượt `12′` ở `150–160 wpm`, 4 câu 40–53 từ, phân loại `leeks/herbs` & `Zone 6 brassicas`, `"for four months"`, `"Why'll"`, `"UF/IFAS"`, đảo nghĩa thành ngữ `"eggs in one basket"`, tỷ lệ rút gọn) |
| **R2-v1 — Compliance, YMYL & Anti-Generic** | **7.5 / 10** *(Compliance)* · **9.0 / 10** *(Anti-Generic)* | `PASS WITH REVISIONS` | 1 lỗi BẮT BUỘC an toàn hóa chất pha bleach (thiếu xả sạch xà phòng trước, thông gió, đọc nhãn chai) + 3 điểm làm mượt (bỏ từ `"poison"` trong TTS, sửa `"pots started bulbing"`, hạ `"top question"` thành `"a question straight from..."`) |
| **R3-v1 — Packaging, Title & Thumbnail** | **8.0 / 10** | `PASS WITH REVISIONS` | Giữ **Title A (9.0/10)**; nâng cấp **Title B 48h** giữ `Seed Starting` + `USDA Zone`; sửa **PA1** (`TOO EARLY?` / `GROW THESE`, bỏ cảnh đất thừa + mũi tên cong, tránh trùng `IN JAN?` của `#110`); sửa **PA2** (`INDOORS VS OUT` / `COLD OR WARM?`, macro mầm đậu/bina, bỏ nhãn góc); bổ sung 4 tags Mỹ; mở rộng câu kết nối `#110` cho cả vùng lạnh |

---

## 2. Nhật ký vá toàn bộ 100% góp ý Vòng 1 (trước khi chạy Vòng 2)
- ✅ **R1 #1 & #2 (Loop #2 & Tổng độ dài `≤ 12′` + L5 `5:00–6:00`):** Rút gọn `~180` từ còn **`~1.730–1.760` từ (`10,5–11,5′` ở `150–165 wpm`)**; tách bảng chữ dày khỏi lời đọc (để thẻ màn hình gánh ma trận trường); kéo **Loop #2** xuống **`≤ 145s`**; đặt **COMMENT_Q (`L22`)** gọn vào vùng `3:05–3:40` ngay sau trả lời photoperiod; kéo nhịp **Tension đất ướt (`L5`)** vào đúng phút **`5:00–6:00`**.
- ✅ **R1 #3–#11 (Chính xác Fact & Toán Zone):** Sửa phân loại `leeks/herbs` (`6–8` tuần) tách khỏi nhóm `10–12` tuần (`celery/onions`); thu hẹp rau cải cuối T1 cho **milder Zone 7**; bỏ `"for four months"` → `"for months"`; sửa `"thirty years of your coldest annual winter nights"`; sửa `"starts losing viability"`; sửa `"fifty percent or lower"`; sửa quote comment `35L`/`4L` chuẩn từng chữ; tách rõ `"if you buy onion sets instead"`; sửa mốc `8+` giờ cho thảo mộc & `"at least fifty-degree soil"` cho cà chua; chỉnh `"Zones eight through ten — or a mild pocket of Zone seven"`; bỏ `"lukewarm water"` chưa có ở `C17` → `"pre-moistened like a wrung-out sponge"`.
- ✅ **R1 #12–#17 & R2 #1–#4 (An toàn, Compliance & TTS):**
  - Bổ sung đủ 3 chốt an toàn thuốc tẩy bleach (`rinse all soap off first`, `well-ventilated area`, `following the bottle label`).
  - Làm sạch TTS đoạn thú cưng ASPCA: dùng `"natural sulfur compounds"`, `"onion, leek, and chive tray"`, `"the ASPCA pet helpline"` (bỏ từ `"poison"`, `"N-propyl disulfide"`, `"allium"` khỏi giọng đọc — giữ nguyên chính xác trên thẻ màn hình `ASPCA Animal Poison Control: (888) 426-4435 (consultation fee may apply)`).
  - Xóa `"Why'll"`, `"soil's"`, `"UF/IFAS"` (đổi sang `"University of Florida Extension"`), bỏ gạch nối treo `"eight- to ten-inch"` → `"eight to ten inches tall"`, bỏ gạch nối dài (`sixty-five hundred Kelvin`, `inch and a half PVC pipe`).
  - Thay thành ngữ ngược nghĩa `"all your eggs in one basket"` → thành ngữ thuận nghĩa (`a stitch in time` / `from seed to harvest`). Nâng rút gọn tự nhiên lên **`≥ 52%`**.
  - Làm mềm `"top question"` → `"a question straight from our last January video"`.
- ✅ **R3 #1–#6 (Packaging & Ending Bridge):** Giữ Title A, nâng cấp Title B 48h, PA1 (`TOO EARLY?` / `GROW THESE`), PA2 (`INDOORS VS OUT` / `COLD OR WARM?`), thêm 4 US tags, mở rộng câu kết nối `#110` cho cả người xem vùng lạnh đang lập lịch tháng sau (`45` từ, `≤ 50w / ≤ 20s`).
