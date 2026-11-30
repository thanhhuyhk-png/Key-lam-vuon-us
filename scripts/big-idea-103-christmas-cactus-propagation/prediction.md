# Prediction — big-idea-103-christmas-cactus-propagation

> Ghi tại GATE Script (30/11/2026). 7–14 ngày sau khi đăng: `python tools/yt_analytics.py retro <videoId>` + `tools/kiem_dinh_ky.py` → đối chiếu trong `retro.md`.
> **Chấm chính:** `views_5d` so với trung vị video dài gần nhất + tỷ trọng US + Smart TV + CTR Studio (48h & 7d) + giây xem/lượt.

| Trường | Giá trị |
|---|---|
| Video | `big-idea-103-christmas-cactus-propagation` |
| **Hạng** | **AN TOÀN** · TOPIC GATE **3/3 ƯU TIÊN** (① franchise giâm cành trong nước · ② ATS 3 kênh outlier ≥ 2 + Google Trends đang lên · ③ «christmas cactus» 115K/th) |
| **Nguồn ý** | **Video đầu tiên đi đường Auto Trend Studio** (chốt 29/11) — tính vào mẫu 6 video so với đường do_trend |
| Loại | Lane A · how-to theo mùa · PHẦN TIẾP THEO `9qcpNPXL4f8` |
| Ngày hoàn tất script | 2026-11-30 |
| **Cửa sổ đăng** | **≤ 10/12/2026** (cầu đã qua đỉnh 25/10, −37,8 %/30 ngày — trễ là mất mùa tặng quà) |
| Compliance Score | **10/10 PUBLISH** (R2 Opus vòng 2; vòng 1 8/10 → đóng D1–D19) |
| Hook | **A3** — vòng 2: Agy 35/35 · Opus 33/35 (hook A gốc 27–28/35, trượt L6) |
| Độ dài TTS | **1.625 từ ≈ 9,8′ @165 wpm** (dưới sàn 1.650 25 từ — không độn) · `gate.py` PASS |

## 1. Title & packaging bet
- **Title:** `Christmas Cactus in Water: 10 Free Plants by Next Christmas` (58 ký tự · 10 từ)
- Keyword-first (L10): ✅ «Christmas Cactus» ký tự 1–16 · «in water» (truy vấn bùng + từ đòn bẩy ATS ×2,28)
- Specific quantity: ✅ 10 (có điều kiện quy tắc 1/3, `PROMISE_OK`) · Leading number: ❌ (keyword đứng đầu thắng)
- Thumbnail (L29): vàng `1 → 10 PLANTS` / trắng `CUT IN FEBRUARY` (R3 vòng 1 — thay `1 → 10 GIFTS`)
- L28: chỉ `en-US`, tắt Auto-dubbing

## 2. Retention bets
- Chủ đề quen: ✅ (cây quà Giáng sinh phổ biến nhất Mỹ)
- Giây 40–55: loop A «one free step before a cutting ever touches the water» gieo 0:33 → trả 2:58 (145 s)
- Phút 4–6: loop B «five weeks apart on how fast roots show up» 4:34 → «here's the answer for your glass» 6:02 + Editorial Signature (bảng 4 mốc ra rễ) · Jenga: ON
- Bước đầu (L24) «count the branch tips» 0:31 · COMMENT_Q ~2:55 · ACTION_TIP (len đỏ) ~1:25 + gọi lại cuối · kết ~11 s

## 3. Engagement bets
- ☑ Nostalgia/đa thế hệ: «who gave it to you?» · ☑ Pet safety: ASPCA ~2:40 · ☐ USDA zone (cây trong nhà)
- Câu kích: «Pointed teeth or rounded scallops, which one's on your windowsill? And who gave it to you?»

## 4. Dự đoán số
| Chỉ số | Baseline (30/11) | Dự đoán |
|---|---|---|
| `views_5d` | trung vị 8 video dài gần nhất **543** · an toàn ≥ 1,5× ≈ **815** · bứt ≥ 5× ≈ **2.715** | **P25 ~450 · P50 ~800 · P75 ~1.500** · P(≥815) ≈ 0,45 · P(≥2.715) ≈ 0,08 *(«Root These 9 in a Glass» 850 là mốc cùng khung)* |
| CTR Studio 48h / 7d | video mới trung vị ~2,6 % | **3,5 % – 5 %** |
| AVD % | video 10–12′ gần nhất 23–25 % | **30 % – 35 %** |
| Tỷ trọng US 7d | video mới 11–30 % | **≥ 60 %** |
| Smart TV | toàn kênh ~29 % | **≥ 40 %** |
| Bình luận / 1K view | 0–1,5 | **≥ 3** (câu hỏi «ai tặng cây») |

## 5. Giả thuyết TEST cho retro
1. **Đường ATS:** video đầu tiên chọn bằng ATS (3/3) có vượt trung vị views_5d không? (tính vào mẫu 6 video)
2. **Hook A3 thay hook đã duyệt:** giữ chân @0:30 ≥ 65 %? So với hook A (không đo được — ghi lại để làm mẫu L6).
3. **Editorial Signature M3 (bảng ra rễ 5:00–6:10):** đường cong phút 5–6 có phẳng không?
4. **Chữ «10» có điều kiện:** bình luận có phàn nàn «cây tôi không đủ 10» không? (L17)
5. **Giọng Quentin (ElevenLabs, nam trầm trung niên, 156 từ/phút) thay giọng clone ai33 «Key gardent»:** giữ chân phút 0–1 và 4–6 có hơn trung vị các video giọng cũ không? Bình luận có nhắc giọng không? Giọng chuẩn kiểu audiobook có lệch luật dân dã L26 không?
6. **Thumbnail `1 → 10 PLANTS` / `CUT IN FEBRUARY`** vs phương án «WAIT TILL FEBRUARY» (Test & Compare).

## 6. Quy tắc dừng & xoay
- Giờ 48: CTR < 3 % trên ≥ 1.000 impressions → xem Test & Compare trước; không đổi title và thumbnail cùng lúc. Title dự phòng: «Christmas Cactus: Turn One Plant Into 10 Free Gifts».
- Ngày 7: views_5d ≥ 815 → nhân khung «1 cây quà → nhiều cây» sang poinsettia/amaryllis (chạy TOPIC GATE trước) · < 400 → ghi bài học, xem lại độ bão hoà góc christmas cactus.
