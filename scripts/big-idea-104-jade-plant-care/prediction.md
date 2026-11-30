# Prediction — big-idea-104-jade-plant-care

> Ghi tại GATE Script (30/11/2026). 7–14 ngày sau khi đăng: `python tools/yt_analytics.py retro <videoId>` + `tools/kiem_dinh_ky.py` → đối chiếu trong `retro.md`.
> **Chấm chính:** `views_5d` so với trung vị video dài gần nhất + tỷ trọng US + Smart TV + CTR Studio (48h & 7d) + giây xem/lượt.

| Trường | Giá trị |
|---|---|
| Video | `big-idea-104-jade-plant-care` |
| **Hạng** | **AN TOÀN** · TOPIC GATE **2/3 GO** (① gần franchise Aloe/succulent · ③ «jade plant care» 9.471/th · ② ❌ chỉ 1 kênh outlier) |
| **Nguồn ý** | Auto Trend Studio (ứng viên #5 báo cáo 30/11) — **video thứ 2 đường ATS** (mẫu 6 video so với đường do_trend) · user chốt «làm theo ATS, không remake» |
| Loại | Lane A · Problem-Fix theo mùa (chăm jade trong nhà mùa đông) · góc đổi vì ⓑ bão hoà «thân to/bonsai» |
| Ngày hoàn tất script | 2026-11-30 |
| **Cửa sổ đăng** | đầu–giữa tháng 12/2026 (đúng mùa nghỉ đông của jade; chủ đề evergreen, không có đỉnh gắt) |
| Compliance Score | **10/10 PUBLISH** (R2 Opus vòng 2; vòng 1 9/10 → đóng D9, D10) |
| Hook | **A** (user chọn) + sửa vòng 2 (E1: cơ chế nghỉ đông ở 0:15) — Agy 29/35 · Opus 30/35 |
| Độ dài TTS | **1.661 từ ≈ 10:04 @165 wpm** · `gate.py` PASS |

## 1. Title & packaging bet
- **Title:** `Jade Plant Dropping Leaves? 3 Winter Care Mistakes to Fix` (57 ký tự · 10 từ) — **đổi ở GATE [3]** từ «Jade Plant Care in Winter: 3 Mistakes Behind Dropping Leaves» vì L17 (ledger chỉ nối rụng lá với tưới).
- Keyword-first (L10): ✅ «Jade Plant» ký tự 1–10 · cụm «jade plant care» bị tách («care» ở giữa) — **TEST nhỏ:** title triệu chứng-trước có thắng title keyword-trước không (so 103).
- Specific quantity: ✅ 3 · Leading number: ❌ · Triệu chứng tự soi: ✅ «Dropping Leaves?»
- Thumbnail (L29): xem `thumbnail-prompts.md` — A `SQUISHY OR WRINKLED?` / `CHECK 2 INCHES DOWN` · B `DECEMBER RULE #1` / `LET THE SOIL DRY`
- L28: chỉ `en-US`, tắt Auto-dubbing

## 2. Retention bets
- Chủ đề quen: ✅ (jade là cây trong nhà phổ biến ở Mỹ)
- Giây 40–55: loop A «right there in the leaves» gieo 0:28 → trả «Now, about those leaves…» 1:41 (73 s) · bước đầu «let's start with the watering can» 0:38 · mẹo ngón tay 2 inch 0:43
- Phút 4–6: loop B «the sunniest window… can be the wrong spot» 3:25 → 6:09 (164 s, sát trần) + khối thú cưng 4:23 + gieo loop C (hoa) 5:57 · Jenga: ON
- COMMENT_Q «What window is your jade sitting in right now?» 3:17 · Editorial Signature: thẻ 4 triệu chứng ~9:05 · kết ~12 s

## 3. Engagement bets
- ☑ Nostalgia/đa thế hệ: «if that jade came from your mother's kitchen… seventy years or more» · ☑ Pet safety: ASPCA 4:23 · ☑ USDA zone 11–12 (2 lần)
- Câu kích bình luận: «What window is your jade sitting in right now? North, south, east, or west?» + «So which mistake was yours?»

## 4. Dự đoán số
| Chỉ số | Baseline (30/11) | Dự đoán |
|---|---|---|
| `views_5d` | trung vị 8 video dài gần nhất **543** · an toàn ≥ 1,5× ≈ **815** · bứt ≥ 5× ≈ **2.715** | **P25 ~300 · P50 ~550 · P75 ~1.000** · P(≥815) ≈ 0,30 · P(≥2.715) ≈ 0,05 *(thiếu ②, chủ đề evergreen ít tính thời sự; bù lại cầu tìm kiếm ổn định 9,5K/th)* |
| CTR Studio 48h / 7d | video mới trung vị ~2,6 % | **3 % – 4,5 %** (triệu chứng + số trên title & thumb) |
| AVD % | video 10–12′ gần nhất 23–25 % | **27 % – 33 %** (3 loop + bảng triệu chứng) |
| Tỷ trọng traffic Search | — | cao hơn 103 (từ khoá evergreen «jade plant care») |

## 5. TEST ghi nhận
1. **Đường ATS (video 2/6):** chủ đề GO 2/3 không có ② — so với 103 (3/3).
2. **Title triệu chứng-trước** (`Jade Plant Dropping Leaves?…`) vs keyword-trước (103) — chỉ so được sau ≥ 3 video mỗi kiểu.
3. **Giọng ElevenLabs Quentin** (TEST từ 103) — lần 2.
4. **Đổi title muộn ở GATE [3]** do L17: ghi lại để retro xem quy trình outline có cần kiểm L17 sớm hơn (ở [1.5]) không.

## 6. Câu hỏi cho retro
- Lời hứa «3 Winter Care Mistakes» có giữ người xem qua lỗi #2/#3 (không nói về rụng lá) không — xem đường cong giữ chân quanh 3:25 và 6:09.
- Search share có cao hơn video theo mùa (103) không?
