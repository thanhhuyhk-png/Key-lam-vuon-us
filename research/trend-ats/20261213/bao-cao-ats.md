# Báo cáo ATS + Đối chiếu Đề xuất YouTube — 13/12/2026 (kenh-lam-vuon-us)

**Làm mới:**
- **Auto Trend Studio (`kenh-lam-vuon-us`):** quét RSS `quet_video_moi` 19/19 kênh thành công (**20 video mới** giai đoạn `08/12 → 12/12/2026`, tổng hợp cùng 25 video `01/12 → 07/12` và top 200 outlier).
- **YouTube Analytics API (`yt_analytics.py sync` + `health` + `discover 28`):** đồng bộ tới `13/12/2026` (`references/yt-discovery-latest.md`, `references/channel-health-latest.json`).
- **Sổ đề tài (`kiem_de_tai.py lap`):** cập nhật `references/so-de-tai.tsv` lên **234 dòng** (`184 video · 40 thư mục · 10 phiếu`).

**Sức khoẻ ngách (ATS):** Ổn định, **70/100** (cầu `×0,89` đi ngang · cung `×0,70` đang giảm · rập khuôn 0% · rủi ro chính sách thấp 85/100).
**Cụm đòn bẩy (ATS `tu_khoa`):** `water` (`×2,09`, 16 kênh) · `fertilizer` (`×1,65`, 11 kênh) · khung `versus_conflict` (`×1,75`, 4 kênh).
**Cụm bẫy cần tránh:** `secret` (`×0,70`, 14 kênh) · khuôn `mistake_secret` (`×0,72`, 15 kênh).

**Cụm Đề xuất YouTube của CHÍNH kênh (`discover 28`, 15/11 → 13/12):**
1. **Avocado từ hạt:** #1 volume — 8/24 video ngoài kênh đẩy Suggested (*TheKiwiGrower*, *Daisy Dawes*, *Boxlapse*, *Haven Gardening*, *SleepyLizard*...) + 11/25 `YT_SEARCH`.
2. **Aloe Vera:** #1 chất lượng xem — 6 video ngoài đẩy Suggested với **avg xem 451–510s** + 6/25 `YT_SEARCH` + độ bền ATS **78,3 (Cầu bền vững quanh năm)**.
3. **Cây trồng trong nước / Giâm cành bằng nước:** video nội bộ kéo chéo #1 (*7 Indoor Plants in JUST Water*, **528s**) + *Living Self-Sufficiently* (848K, 316s) + top-3 catalog kênh (`12.386 views`).
4. **Root Cellar / Bảo quản rau mùa đông:** 4/25 `YT_SEARCH` + *Whole-Fed Homestead* / *Country Living Experience* — tuy nhiên kênh vừa đăng `big-idea-095` (`20/11`, 23 ngày trước) nên tạm chưa làm tiếp ngay.

**Lưu ý nhịp danh mục:** >6 video gần nhất đều là **Lane A** (`095–099`, `103–106`) → đang thiếu suất **Lane B Remake (1/3)** và **Cú đánh lớn (1/4)**, đồng thời cần duy trì **1/4 phần tiếp theo catalog**.

---

## Bảng ứng viên khớp Đề xuất YouTube + ATS (đã qua Bậc 0 `kiem_de_tai.py`)

| # | Chủ thể & Góc đề xuất | Lane / Hạng | Bậc 0 (`kiem_de_tai.py`) | ① Kênh mình & Đề xuất YT | ② Trend ATS (01–12/12 & outlier) | ③ Keyword US (vidIQ) | Trạng thái sơ bộ |
|---|---|---|---|---|---|---|---|
| 1 | **Avocado từ hạt — Sau khi nảy mầm (4 lỗi chăm cây bơ con trong nhà)** | Lane A · **Phần tiếp theo catalog** (`Grow Avocado From Seed`) | 🟡 CẢNH BÁO *(khác khung video 28/06; video cùng khung đã 246 ngày >180d)* | ✅ **Mạnh nhất:** Top-2 catalog (`29.827v`, AVD 32%), 8/24 Suggested ngoài + 11/25 `YT_SEARCH` | ⏳ Chưa có outlier mới 30d trên ATS (cần đo ②/Trends hoặc dùng cổng Phần tiếp theo + ③) | ⏳ Chưa đo *(cần chạy `nhu_cau_tu_khoa_vidiq` — có cổng)* | **ƯU TIÊN #1 (Phần tiếp theo catalog)** — cần ③ đạt để chốt 2/3 |
| 2 | **Quả mọng lâu năm chịu lạnh thay Raspberry (`Forget Raspberries / Perennial Berries`)** | **Lane B Remake** · **Cú đánh lớn** *(bù nhịp 1/3 remake)* | ✅ **ĐẠT** *(sạch 100%)* | 🟡 Vừa đăng *Blueberries* (`11/12`, cùng cụm quả mọng; chưa có hit cũ) | ✅ **Rất nóng:** `jC_-UdwNcY8` (*Golden Seniors Living*, 12/12) **8.336v <24h** · `LEnDrMi3Ig4` (10/12) **2.710v** · `F3qG-2VucFk` **223K (`×49,2`)** · hợp khung `versus_conflict` (`×1,75`) | ⏳ Chưa đo *(lọc giống phổ biến Mỹ, tránh cây lạ)* | **ƯU TIÊN #2 (Lane B Remake / Cú đánh lớn)** — cần tái thẩm R1 + đo ③ |
| 3 | **Nhân giống Hương thảo trong nước (`Propagate Rosemary Cuttings in Water`)** | Lane A · **Nối hit giâm cành** | 🟡 CẢNH BÁO *(1 video cũ 04/05 khác khung)* | ✅ **Rất mạnh:** Top-3 catalog *Rooting Cuttings in Water* (`12.386v`, AVD 33,6%) + Suggested *Living Self-Sufficiently* (`316s`) + nội bộ *Water Plants* (`528s`) | 🟡 1 kênh mới đăng: `1J9lxBvl5o8` (*Simply Green*, 11/12) + đòn bẩy **`water` (`×2,09`)** | ⏳ Chưa đo *(cần đo `rosemary cuttings in water` / `propagate rosemary`)* | **ƯU TIÊN #3 (An toàn, đúng tệp US)** — cần ③ đạt để chốt 2/3 |
| 4 | **Phân bón tự chế tại nhà — Tỷ lệ đúng & sai lầm (`Homemade Garden Fertilizer`)** | Lane A · **Science-Backed** | ✅ **ĐẠT** *(sạch 100%)* | ❌ Chưa có trong top-5 catalog | 🟡 Đòn bẩy **`fertilizer` (`×1,65`, 11 kênh)** + khung `versus_conflict` (`×1,75`) + `bQ_Elurf4JQ` (*Evergreen Seniors*, 12/12) | ⏳ Chưa đo *(cần đo `homemade garden fertilizer`)* | **ƯU TIÊN #4** — cần cả ② Trends lên + ③ vidIQ để đủ 2/3 |
| 5 | **Đổ đầy luống nâng \$0 mùa đông (`Fill Raised Bed for \$0 This Winter`)** | Lane A · Dollar-Value | 🟡 CẢNH BÁO *(khác khung video 17/04 `788 views_5d`)* | ✅ Có tiền lệ tốt (*Raised Bed Soil Mix* `1.489v`, `788 views_5d`) | 🟡 1 kênh mới: `UH0zIKFHd6c` (*Evergreen Seniors*, 07/12, **1.379v**) — đúng mùa chuẩn bị luống | ⏳ Chưa đo | **Theo dõi / dự phòng** |
| 6 | **Tỏi mọc mầm bệ cửa sổ mùa đông (`Sprouted Garlic on Windowsill`)** | Lane A | 🟡 CẢNH BÁO *(trùng chủ thể video 09/10 `544 views_5d`, khác khung)* | 🟡 Cùng khung đồ bếp → cây mới của hit Avocado | 🟡 2 kênh cách nhau 40 ngày: `iD8gcVp5WZU` (*Backyard Buddy*, 08/12) + `l-E2RjrbP80` (`28/10`, **45,9K, `×13,1`**) | ⏳ Chưa đo | **Dự phòng** |
| 7 | **Rau mùa đông trong nhà không đất (`Indoor Winter Vegetables — No Soil`)** | Lane A / Remake | 🟡 CẢNH BÁO *(trùng tiêu đề `0,62` với `big-idea-062-sunny-window-winter-veggies`)* | ✅ Suggested *18 Houseplants Without Sunlight* (`341s`) + nội bộ *Water Plants* (`528s`) | ✅ **Đa kênh 4 kênh (02–10/12):** `H4WSvs2jj7I` (*Backyard Buddy*, 1.016v), `TD_DcUJvuRc` (*Plant Explainer*, 2.509v), `J0WNsTez7JY` (*Golden Seniors*, 2.478v), `x5u1M5tUF3o` (*EverGreen*) | ⏳ Chưa đo *(cần tách hẳn góc "trồng nước không đất" khỏi 062)* | **Đẹp nếu xác minh không trùng 062** |

### ⛔ Đã loại / Chặn ở Bậc 0 (không mở kịch bản mới)
- **Aloe Vera (viết mới):** 🔴 **CHẶN** — trùng `big-idea-100-aloe-sequel` (*Free Aloe Vera Plants: Separate Pups the Easy Way*, mới 21 ngày, chưa đăng). **Khuyến nghị:** dựng & đăng ngay `big-idea-100-aloe-sequel` để hứng luồng Suggested `451–510s` đang có sẵn!
- **Snake Plant cứu lá vàng/mềm:** 🔴 **CHẶN** — đã có 3 video cứu Snake Plant trong 180 ngày (`28/07`, `15/08`, `30/09`).
- **Root Cellar / bảo quản cà rốt-khoai tây:** 🟡 **CẢNH BÁO SÁT NGÀY** — vừa đăng `big-idea-095-root-cellar-humidity-zones` (`20/11`, 23 ngày trước, `330 views_5d`) → chưa làm tiếp ngay.

---

## Tồn kho sẵn có trong workspace (khớp đề xuất — ưu tiên xuất bản song song)
- `scripts/big-idea-100-aloe-sequel` — kịch bản đã duyệt & phản biện 2 vòng (`22/11`), chưa làm giọng/hình → **khớp mạnh nhất với luồng Suggested `451–510s`**.
- `scripts/big-idea-106-lemon-tree-winter-care` — đã dựng xong bản build + thumbnail (`10/12`), sẵn đăng → **khớp Top-4 catalog (`9.213v`)**.
- `scripts/big-idea-104-jade-plant-care` — đã dựng xong (`01/12`), chưa thấy đăng lên kênh.

---

## Hạn chế lượt quét 13/12
- Sau lần server reload ngắn, cần chạy bổ sung bước **③ `nhu_cau_tu_khoa_vidiq`** (có cổng xác nhận, tốn credit vidIQ) + **ⓑ `chay_do_de_tai`** cho 2–3 ứng viên user chọn từ bảng trên trước khi chốt vào `outline.md` (Bước 1).
- ⛔ Không tự chọn đề tài thay user — chờ user chọn 1–3 ứng viên để chạy nốt cổng ③ & ⓑ.
