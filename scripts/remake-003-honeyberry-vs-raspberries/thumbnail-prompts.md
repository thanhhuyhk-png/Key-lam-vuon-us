# Thumbnail — remake-003 (Tập 108) · Forget Raspberries! This Berry Is 10x Better (Nobody Grows It)

> 14/12/2026 · Mode 1 (hai concept khác hẳn, đã duyệt GATE [3] sau Phản biện Đóng gói R3 Vòng 2: PA1 **8/10** khuyên render trước · PA2 nâng cấp Before→After ❌/✅ sạch lặp) · ảnh nền sạch `no text`, chữ 2 tầng ALL CAPS ghép bằng Pillow (`thumb108.py`, L29).

## Hai biến thể

| | PA1 (Chính — render trước, 8/10) | PA2 (Test & Compare) |
|---|---|---|
| Đòn tâm lý | Mâm xôi táp lạnh chết ngọn ❌ → Honeyberry chịu −40°F & hoa chịu sương 19°F ✅ | Gốc mâm xôi mọc chồi lan phá bãi cỏ ❌ → Bụi Honeyberry gọn sạch 0 chồi rễ ✅ |
| Dòng vàng (≤4 từ) | `SURVIVES -40°F` (2 từ) | `HARDY TO -40°F` (3 từ) |
| Dòng trắng (≤4 từ) | `BEATS 19°F FROST` (3 từ) | `NO SUCKERS` (2 từ) |
| Bố cục | Before→After ❌/✅ chia đôi, 2 chủ thể chiếm ~70% phần dưới, nền trên tối dịu để ghép chữ 2 tầng, faceless | Before→After ❌/✅ chia đôi: trái gốc mâm xôi chồi lan dày vào bãi cỏ ❌, phải bụi honeyberry gọn sạch trên lớp phủ gỗ + quả cắt đôi ruột tím đỏ ✅, faceless |
| Markup (Pillow L29) | Badge ❌ góc dưới-trái, badge ✅ góc dưới-phải, vòng đứt đỏ quanh ngọn mâm xôi táp lạnh + mũi tên đỏ/vàng trỏ sang chùm honeyberry ruột tím | Badge ❌ góc dưới-trái, badge ✅ góc dưới-phải, vòng đứt đỏ quanh vùng chồi rễ lan vào cỏ + mũi tên trỏ sang bụi honeyberry gọn |
| Khớp 60s đầu | Khớp trực diện bằng chứng <20s (`-40°F` C01 / `19°F` C02) & Round 1 (`winter tip dieback` C07), 0 từ trùng tiêu đề (1+1=3) | Khớp `-40°F` (C01) & Round 2 `doesn't sucker` (C05 vs C06), 0 từ trùng tiêu đề |

## MASTER PROMPT A (clean plate, 16:9, strictly no text)
```
A photorealistic 16:9 YouTube thumbnail background plate for an American home-gardening documentary channel. High contrast, crisp natural outdoor morning daylight, true-to-life greens and deep berry blues, documentary realism. NO human face, NO hands, NO people anywhere in frame.

SCENE: Clean side-by-side split comparison filling the lower 68 percent of the frame against a softly blurred dark cedar backyard fence and deep evergreen shadow in the upper 35 percent (dark calm negative space reserved for bold typography added later).
- LEFT HALF: Winter-damaged red raspberry canes in an American backyard garden with shriveled, blackened, frostbitten cane tips and dried brown dead buds dusted with pale white frost rime, looking visibly damaged by a harsh cold snap.
- RIGHT HALF: A lush, thriving honeyberry (haskap, Lonicera caerulea) branch bursting with abundant clusters of distinctive ELONGATED OVAL dark navy-blue berries with soft dusty bloom (strictly oblong tubular-oval shape, NOT round blueberries and NOT red berries), nestled among healthy green leaves; in the lower-right foreground, one ripe elongated honeyberry is cleanly sliced in half lengthwise revealing vivid deep ruby-purple crimson flesh inside.

STRICTLY NO TEXT, no letters, no words, no numbers, no labels, no arrows, no icons, no checkmarks, no X marks, no dividing line graphic, no watermark anywhere in the image.

Negative: no text, no typography, no face, no hands, no person, no round blueberries, no red honeysuckle berries, no watermark, no logo, no UI, no arrows, no badges, no neon artificial color, no plastic fake fruit.
```

## MASTER PROMPT B (clean plate, 16:9, strictly no text)
```
A photorealistic 16:9 YouTube thumbnail background plate for an American home-gardening documentary channel. High contrast, natural outdoor daylight, true-to-life greens and rich dark soil tones, documentary realism. NO human face, NO hands, NO people anywhere in frame.

SCENE: Clean side-by-side split comparison filling the lower 68 percent of the frame against a softly blurred dark shaded backyard garden background in the upper 35 percent (dark calm negative space reserved for bold typography added later).
- LEFT HALF: A messy, overgrown red raspberry patch edge in a Midwest American backyard where dozens of unruly thorny green raspberry root-sucker shoots are aggressively spreading outward and popping up all through an adjacent green grass lawn.
- RIGHT HALF: A single tidy, compact, well-behaved honeyberry (haskap, Lonicera caerulea) shrub growing neatly in clean dark wood-chip mulch with zero spreading runners anywhere around its base, loaded with clusters of ELONGATED OVAL dark navy-blue berries (strictly oblong shape, NOT round berries), with one halved elongated honeyberry resting in the lower-right foreground showing rich crimson-purple flesh inside.

STRICTLY NO TEXT, no letters, no words, no numbers, no labels, no arrows, no icons, no checkmarks, no X marks, no watermark anywhere in the image.

Negative: no text, no typography, no face, no hands, no person, no round blueberries, no red berries on right half, no watermark, no logo, no UI, no arrows, no badges, no neon green, no plastic fake plants.
```

## Ghép chữ (Pillow L29 — `thumb108.py`, 1280×720)
- Dòng vàng `#FFD60A`, font Impact, viền đen dày 10–11 px + nền tối chuyển mềm (scrim trên 35%) giúp chữ 2 tầng đọc sắc nét trên cả mobile 200px lẫn Smart TV 55–65″.
- Xuất cả bản 1280×720 (`thumbnail-a.jpg`, `thumbnail-b.jpg`) và bản thu nhỏ 320×180 (`thumbnail-a-200px.jpg`, `thumbnail-b-200px.jpg`) để tự kiểm bằng mắt.
- **L34:** Ảnh nền là ảnh AI tả thực → bắt buộc tích **Altered or synthetic content** trong YouTube Studio trước khi Public.
