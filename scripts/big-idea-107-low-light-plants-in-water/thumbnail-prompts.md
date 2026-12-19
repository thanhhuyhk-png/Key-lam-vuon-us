# Thumbnail — big-idea-107 · 7 Low Light Indoor Plants in Water (No Soil, No Bugs)

> 13/12/2026 · Mode 1 (hai concept khác hẳn, đã qua Phản biện Đóng gói R3 Vòng 2: PA1 9/10 · PA2 đã nâng cấp bỏ huy hiệu 7 + thêm triệu chứng lọ đục) · ảnh nền sạch `no text`, chữ 2 tầng ALL CAPS ghép bằng Pillow (`thumb107.py`, L29).

## Hai biến thể

| | PA1 (Khuyên render trước — 9/10) | PA2 (Test & Compare) |
|---|---|---|
| Đòn tâm lý | Triệu chứng nhìn thấy → kết quả rễ trắng sạch | Sợ thối rễ → mẹo giữ bình sạch làm ngay |
| Dòng vàng (≤4 từ) | `CLOUDY JAR?` (2 từ) | `ROTTING ROOTS?` (2 từ) |
| Dòng trắng (≤4 từ) | `CLEAN WHITE ROOTS` (3 từ) | `CLEAN JAR FIX` (3 từ) |
| Bố cục | Before→After ❌/✅ chia đôi, 2 bình chiếm ~75% khung, faceless | Đôi tay faceless nhấc cành rễ trắng khỏi bình sạch (phải) + lọ đục có lá ngập (góc trái tiền cảnh) |
| Markup (Pillow L29) | Badge ❌ góc dưới-trái, badge ✅ góc dưới-phải, vòng đứt đỏ quanh lá ngập nước + mũi tên vàng nối sang rễ trắng sạch | Khoanh xanh lá ✅ quanh đoạn thân đã tuốt sạch lá + khoanh đỏ ❌ quanh lọ nước đục góc trái + mũi tên vàng |
| Khớp 60s đầu | Khớp trực diện mở đầu nước đục/thối @0:05 (C03, C04) + tuốt lá ngập @0:21 (C05), 0 từ trùng tiêu đề (1+1=3), không chạm D1 | Khớp vi khuẩn gây thối (C03) + thao tác tuốt lá dưới mực nước (C05), 0 từ trùng tiêu đề |

## MASTER PROMPT A (clean plate, 16:9, strictly no text)
```
A photorealistic 16:9 YouTube thumbnail background plate for an American home-gardening documentary channel. High contrast, crisp natural daylight from a side apartment window, true-to-life greens, clean whites, rich dark warm wood background. NO human face, NO hands, NO people anywhere in frame.

SCENE: Side-by-side comparison of two large clear glass mason jars resting on a warm rustic wooden table, filling the lower 68 percent of the frame.
- LEFT JAR: Filled with visibly murky, hazy greenish-cloudy stale water, with two soggy submerged green leaves decaying underneath the waterline around pale stems of a drooping houseplant cutting.
- RIGHT JAR: Filled with sparkling crystal-clear fresh water holding lush solid dark-green Pothos and Chinese Evergreen cuttings with completely bare stripped green stems below the waterline and abundant bright crisp white healthy roots clearly visible through the clean glass.
- BACKGROUND & NEGATIVE SPACE: Softly blurred dark warm wooden apartment wall and subtle soft indirect window glow on the far right edge; keep the upper 35 percent of the image dark, calm, and softly blurred as clean negative space for bold typography added later.

STRICTLY NO TEXT, no letters, no words, no numbers, no labels, no arrows, no icons, no checkmarks, no X marks, no watermark anywhere in the image.

Negative: no text, no typography, no face, no hands, no person, no watermark, no logo, no UI, no arrows, no badges, no neon artificial green, no plastic fake plants.
```

## MASTER PROMPT B (clean plate, 16:9, strictly no text)
```
A photorealistic 16:9 YouTube thumbnail background plate for an American home-gardening documentary channel. High contrast, warm natural indirect window light, documentary realism, true-to-life greens. NO human face, NO head, NO torso — ONLY an older woman's clean hands and wrists in cream cable-knit sweater cuffs entering from the right edge as a prop.

SCENE: On a warm Midwest farmhouse butcher-block counter beside a softly blurred window.
- RIGHT 58 PERCENT (Main focal point): Clean hands gently lifting a vibrant solid dark-green Pothos cutting with a completely bare stripped lower stem and crisp, bright white healthy roots just above a sparkling crystal-clear glass mason jar of fresh water. Five natural fingers, relaxed natural grip.
- LOWER-LEFT FOREGROUND (Secondary symptom): A smaller clear glass mason jar sitting slightly out of focus on the lower left counter filled with murky brownish-cloudy water and two soggy submerged green leaves trapped below the waterline.
- UPPER-LEFT NEGATIVE SPACE: Keep the upper-left 45 percent of the image dark, warm, and softly blurred as clean negative space for bold two-tier typography added later.

STRICTLY NO TEXT, no letters, no words, no numbers, no labels, no arrows, no icons, no checkmarks, no watermark anywhere in the image.

Negative: no text, no typography, no face, no head, no full body, no extra fingers, no distorted hands, no watermark, no logo, no UI, no arrows, no badges, no neon green, no plastic plants.
```

## Ghép chữ (Pillow L29 — `thumb107.py`, 1280×720)
- Dòng vàng `#FFD60A`, font Impact, viền đen dày 10–11 px + nền tối chuyển mềm (scrim) giúp chữ trắng `CLEAN WHITE ROOTS` / `CLEAN JAR FIX` không bị lóa trên cửa sổ sáng.
- Xuất cả bản 1280×720 (`thumbnail-a.jpg`, `thumbnail-b.jpg`) và bản thu nhỏ 320×180 (`thumbnail-a-200px.jpg`, `thumbnail-b-200px.jpg`) để tự kiểm độ dễ đọc trên mobile.
- **L34:** Ảnh nền là ảnh AI tả thực → bắt buộc tích **Altered or synthetic content** trong YouTube Studio trước khi Public.
