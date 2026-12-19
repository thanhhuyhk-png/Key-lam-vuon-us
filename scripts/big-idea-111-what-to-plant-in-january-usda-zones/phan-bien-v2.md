# Phản biện độc lập Vòng 2 (3R-v2) — Episode #111

> **Episode:** `big-idea-111-what-to-plant-in-january-usda-zones`
> **Ngày chạy:** `2026-12-16` · **3 subagent độc lập mới (`research` read-only):** `R1-v2` (`a8f47620`), `R2-v2` (`33d457bc`), `R3-v2` (`ad1bdef2`).
> **Cổng máy chốt cuối (`chot-gate-3`):** **`7/7 PASS` (`0` FAIL · `0` cảnh báo · `1.869` từ ≈ `11.3′` · `0.00%` trùng 5 đối thủ · `0` khuôn chung với 5 tập gần nhất · `CLEAN` compliance)**.

---

## 1. Bảng điểm đối chiếu Vòng 1 → Vòng 2
| Vai trò | Vòng 1 | Vòng 2 | Kết luận V2 | Ghi chú chốt |
|---|---:|---:|---|---|
| **R1 — Script, Fact & Retention** | `6.8 / 10` | **`8.1 / 10`** *(→ ~9.2 sau 4 micro-fix cuối)* | **`PASS WITH MINOR NOTES`** (`0` blocker) | 100% số liệu khớp `allowed-numbers.json`, 12/12 header khớp verbatim; đã áp nốt 4 micro-fix cuối ngay sau V2 (`soil is workable`, `sprouting is usable`, `Maryland & Iowa State` cho 8–10w hành, `Besides onions`, tách 6 câu dài 41–51w xuống ≤32w, nâng rút gọn lên ≥50%). |
| **R2 — Compliance, YMYL & Anti-Generic** | `7.5 / 9.0` | **`9.8 / 10`** *(Compliance)* · **`9.3 / 10`** *(Anti-Generic)* | **`PASS`** (`0` blocker) | 4/4 chốt an toàn pha bleach đạt 100%; đoạn thú cưng ASPCA sạch 100% từ nhạy cảm (`0` `"poison"`/`"toxic"`/`"kill"`); trích dẫn comment thật trung thực 100%; nhớ hiện thẻ màn hình đầy đủ `ASPCA Animal Poison Control: (888) 426-4435 (consultation fee may apply)` và tích `ALTERED_CONTENT: YES` nếu dùng ảnh/clip AI (L34). |
| **R3 — Packaging, Title & Thumbnail** | `8.0 / 10` | **`9.4 / 10`** | **`PASS`** (`0` blocker) | 6/6 hạng mục V1 đã vá sạch: Title A (`52c`) & Title B 48h (`54c`) giữ chặt khóa tệp Mỹ (`Seed Starting` + `USDA Zone`, 0 `"Winter Vegetables"`/`"Winter Gardening"`), xoay 3 từ đầu sạch vs `#110`; PA1 (`TOO EARLY?` / `GROW THESE`) & PA2 (`INDOORS VS OUT` / `COLD OR WARM?`) 0% trùng chữ Title A & `#110`, 1 chủ thể/nửa; 14 US tags (`335c`); câu kết `45` từ (`~17s`) nối mượt sang `#110` cho cả vùng ấm lẫn vùng lạnh. |

---

## 2. Ghi chú sản xuất mang sang Bước [5] (Voice + Dựng hình + Thumbnail)
1. **Thẻ màn hình ASPCA (Line 48 — từ R2-v2):** Bắt buộc hiện đủ `ASPCA Animal Poison Control: (888) 426-4435 (consultation fee may apply)` khi đọc đoạn khay hành/tỏi tây/hẹ.
2. **Thẻ chữ & 200px (từ R3-v2):**
   - **PA1 (`TOO EARLY?` / `GROW THESE`):** Viền khoanh đỏ nét đứt đậm (`6–8px` ở 720p) quanh thân cà chua con gầy yếu; crop chặt khay hành & thảo mộc bên phải thành 1 khối xanh thống nhất.
   - **PA2 (`INDOORS VS OUT` / `COLD OR WARM?`):** Tách mạnh tông nhiệt màu (xanh tuyết lạnh bên trái vs vàng ấm nắng sáng bên phải), **0** nhãn góc.
   - **A/B Pairing 48h:** Nếu kích hoạt **Title B** (`January Seed Starting by USDA Zone: Start Now vs. Wait`) sau 48h, ưu tiên ghép với **PA1** (`TOO EARLY?` / `GROW THESE`) để tránh lặp từ `vs.`/`VS` với PA2.
3. **Altered Content (L34):** Khai **`Altered or synthetic content = YES`** trong YouTube Studio nếu bản dựng dùng clip/ảnh AI tả thực.
4. **Nhạc nền bước [5]:** `#110` đã dùng `holiday-acoustic__64129537_2.m4a` → `#111` bắt buộc chọn bài nhạc khác!
