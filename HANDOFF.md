# HANDOFF — Garden US · 30/11/2026

> Gói bàn giao để agent khác làm tiếp. Đọc hết tệp này trước khi làm. Chat với user bằng **tiếng Việt**; sản phẩm cho kênh Mỹ (kịch bản, prompt, SEO) bằng tiếng Anh.
> Nhánh: `garden/ats-topic-source-103` (chưa push). Luật dự án: `CLAUDE.md` · luật hình: `references/garden-doc-visual-bible.md` · luật kịch bản: `references/lessons-learned.md` (ACTIVE RULES).

## 1. Trạng thái

| Video | Đã xong | Còn lại |
|---|---|---|
| **103** Christmas cactus (`scripts/big-idea-103-christmas-cactus-propagation`) | Kịch bản → SEO · giọng Quentin · 59 clip Muse (QC mặt, cắt/loại) · bản dựng đầy đủ `build/final-music.mp4` (624,7 s, −14,2 LUFS, nhạc 0–60 s) · thumbnail A/B `thumbnail-a.jpg` / `thumbnail-b.jpg` · chapters theo giọng thật | Chưa đăng. Tiếng nền/foley **mới tạo** (`tools/garden_sfx.py` → `_LIBRARY/sfx/`) nhưng **chưa nghe kiểm** và **chưa dựng lại** 103 với chúng. User giữ nguyên thumbnail B dù cành ngập sâu (C14). |
| **104** Jade plant (`scripts/big-idea-104-jade-plant-care`) | ATS → TOPIC GATE 2/3 · outline · research (44 claim) · hook A · spine · kịch bản 1.661 từ (gate.py PASS) · 3R 2 vòng (Risk 10/10) · title đổi ở GATE [3]: **«Jade Plant Dropping Leaves? 3 Winter Care Mistakes to Fix»** · prediction · seo-en (chapters theo giọng thật) · thumbnail prompts A/B · **giọng Quentin** `voice/` (644,9 s, 154,5 wpm, khớp 100 %) · **video-map** 63 cảnh (51 AI · 12 thẻ, check PASS) · `footage/render-plan.json` 83 clip | **Bước kế: render 83 clip Muse** (user đã đồng ý «Render trên Muse» 30/11) → tải → QC → `garden_cut` → nhạc → thumbnail render → đăng |

## 2. Việc tiếp theo cho 104 (theo thứ tự)

1. **Render Muse** — mỗi job trong `scripts/big-idea-104-jade-plant-care/footage/render-plan.json` (`jobs[].prompt`, `giay 10`, `khung 16:9`, `khong_chu true`, `chong_tinh true`):
   - Pha 1: `mcp__goha__muse_video` **không** `xac_nhan` → nhận `ma_xac_nhan` (hết hạn 600 s).
   - Pha 2: gọi lại **y nguyên `mo_ta`** + cùng `idempotency_key` (đặt `g104-<file không .mp4>`) + `xac_nhan: true` + `ma_xac_nhan`.
   - Ghi `file → job_id` vào `footage/render-jobs.json` (dạng `{"engine":"muse","jobs":{...}}` như 103).
   - HTTP 500 ở pha 2 → làm lại pha 1 với khoá mới (`…b`, `…c`); trước khi gửi lại kiểm `tac_vu_liet_ke` xem job có được tạo không.
   - Kết quả `tra-loi.md` chứa `video_daily_budget_exhausted` = tài khoản hết hạn mức 24 h → **không thử lại ngay**, ghi lại, gửi sau.
   - Lúc bàn giao `muse_trang_thai` trả HTTP 500 — kiểm lại App Goha trước khi gửi.
2. **Tải về**: `mcp__goha__get_job_results` → `mcp__goha__download_job_result` (`index` của `video.mp4`, thường là 1) vào `D:/0002-Team A Nam/_LIBRARY/_inbox/104/ai/<file>`. (API cục bộ 127.0.0.1:48322 cần token `GOHA_FLOW_TOKEN` — **chưa cấu hình**, nên tải qua MCP.)
3. **QC** (bắt buộc, bài học 103): ảnh tổng hợp 3 khung/clip + dải 1 giây cho clip có người → **cắt bỏ đoạn lộ mặt** (bản gốc vào `_goc/`, loại vào `_loai/`, sổ `_qc/qc-104.json`). Soát loài *Crassula ovata* (lá dày bầu dục, không Portulacaria/peperomia), tay 5 ngón, không chữ. OpenCV 5 trên máy **không có Haar** → soát bằng mắt (script dải khung xem `scratchpad/strip.py` của phiên trước — viết lại nếu mất).
4. **Dựng**: `python -X utf8 tools/garden_cut.py plan scripts/big-idea-104-jade-plant-care/video-map.json --ai-dir "D:/0002-Team A Nam/_LIBRARY/_inbox/104/ai"` → kiểm `footage/shotlist.csv` (không chồng shot, không shot bắt đầu sau đuôi clip, tổng = độ dài giọng) → `render` (chạy nền, ~10 phút) → `python -X utf8 tools/garden_music.py mix <build/final.mp4> _LIBRARY/music/holiday-acoustic__64129537_2.m4a --vol 0.09 --end 60 --fade 4` (hoặc nhạc khác hợp mùa đông, không lễ hội). ⚠️ **Loop B 174,7 s** (3:33 → 6:28): không chèn khoảng câm/hiệu ứng làm dài đoạn này.
5. **Thumbnail**: `thumbnail-prompts.md` (A `SQUISHY OR WRINKLED?` / `CHECK 2 INCHES DOWN` · B `DECEMBER RULE #1` / `LET THE SOIL DRY`) → nền sạch bằng `mcp__goha__muse_anh` (2 pha như video) → ghép chữ bằng script kiểu `scripts/big-idea-103-…/footage/thumb103.py`.
6. Kiểm tiếng nền/foley `_LIBRARY/sfx/` (user dừng lần nghe thử bằng earshot — **hỏi user trước** khi dùng earshot).

## 3. Quyết định user đã chốt (đừng hỏi lại)
- Tìm chủ đề: **chỉ theo Auto Trend Studio**; 104 user nói «làm theo ATS, không remake» (bỏ qua tỷ lệ 1/3 remake lần này).
- Giọng: ElevenLabs **Quentin** `Aa6nEBJJMKJwJkCx8VU2` (TEST 103 → 104); `tools/eleven_voice.py <script.md> --go`.
- Hình: **video AI là nguồn chính**, stock thật chỉ phụ hoạ, không cần đúng loài (sửa luật 30/11). Render **chỉ bằng Muse**; chờ Agy xong việc của nó rồi mới render để tránh xung đột. «Render thoải mái, không lặp hình» → đủ clip phủ từng cảnh (`no_repeat`).
- 103: thumbnail B giữ nguyên; scene 16 đổi thành thẻ `two` (Muse 2 lần vẽ sai răng lá).

## 4. Bẫy đã gặp (đọc kỹ)
- **Muse tự chèn câu «show unmistakable physical action and gentle camera movement»** → clip có tay thường kéo máy ra lộ mặt. Prompt phải có «ONLY the hands and wrists… no head, no face… camera never tilts up and never pulls back» hoặc cảnh không người; biến thể không được «wider». Map 104 đã làm vậy.
- `garden_cut.py` đã sửa 30/11 (commit `014807a`): cảnh không còn clip → để trống cho topic fallback; không mượn clip hết đoạn; thẻ `hold` dài hơn cảnh từng làm hình chậm hơn tiếng ~10 s (đã sửa — cảnh sau bắt đầu từ cuối thẻ). Sau khi đổi clip, **chạy lại `plan` trước `render`**.
- `garden-seo` (Haiku) từng tính chapters vượt độ dài video và viết câu nói quá nguồn → luôn kiểm lại `seo-en.md`, tính chapters từ `voice/voice.words.json`.
- Luật L17: title phải khớp nguồn từng chữ hứa (104 đổi title muộn vì «Behind Dropping Leaves»).
- Thư mục `footage/` bị `.gitignore`; bộ dựng 104 (`build_map104.py`, `render_plan104.py`, `render-plan.json`) được thêm bằng `git add -f`.
- `voice/chunks/` = bộ nhớ đệm ElevenLabs, không commit.

## 5. Bảo mật
Khoá API (ElevenLabs, key4u, vidIQ, Goha) chỉ đọc từ `.env` / `~/.claude/vidiq_keys.txt` — **không in ra, không chép vào tệp khác**. Trước công cụ tốn credit vidIQ: xem số dư và báo user dùng tài khoản nào.

## 6. CẬP NHẬT 01/12/2026 — 104 đã dựng xong (thay cho mục 2)
- **Clip:** 83/83 đã gửi Muse, 82 tải về `_LIBRARY/_inbox/104/ai/` (QC: `_LIBRARY/_inbox/104/_qc/qc-104.json`, không lộ mặt). `104-47` bị Muse từ chối (policy) → dùng `104-47-2`. `104-10` đã cắt đuôi (bản gốc `_goc/`).
- **Bản dựng:** `scripts/big-idea-104-jade-plant-care/build/final-music.mp4` (644,9 s, −14,4 LUFS, nhạc 0–60 s). Cần `footage/picks-resolved.csv` rỗng (chỉ có tiêu đề) cho `garden_cut.py plan`; thẻ `timeline` có số hình = số mục + 1 nên `card.at` phải đủ số mốc (lỗi cũ ở 104-55 đã sửa trong `video-map.json` và `build_map104.py`).
- **Thumbnail:** `thumbnail-a.jpg` / `thumbnail-b.jpg` (+ bản 200 px) ghép bằng `footage/thumb104.py` từ nền Muse `thumbnail-*-clean.png`.
- **Mẹo Muse:** lệnh đầu tiên của mỗi đợt gọi song song hay báo HTTP 500 (không tạo job, không tốn lượt) → đặt một lệnh lấy ước tính miễn phí lên đầu đợt.
- **Còn lại:** nghe kiểm tiếng nền/foley `_LIBRARY/sfx/` (hỏi user trước khi dùng earshot) → dựng lại có foley nếu muốn → duyệt → đăng (Test & Compare A vs B, title giữ nguyên). Chưa commit.

## 7. CẬP NHẬT 13/12/2026 — `big-idea-107-low-light-plants-in-water` (Chi tiết ở `scripts/big-idea-107-low-light-plants-in-water/HANDOFF-107.md`)
- **YouTube OAuth & ATS:** nâng cấp `tools/yt_analytics.py` (`whoami`, `auth`, `discover`), refresh baseline 13/12 (`median_5d_views=359`, AVD `30,0 %`, `cTuGnXMSdnw` #1 kéo chéo avg 528s) + `research/trend-ats/20261213/bao-cao-ats.md`.
- **107 đã xong 100% tiền kỳ + giọng + stock + ảnh QC + thumbnail + bản dựng nháp:**
  - Title chốt GATE [3] (R3): **`7 Low Light Indoor Plants in Water (No Soil, No Bugs)`** (53 ký tự) · Phần tiếp theo trực tiếp của `cTuGnXMSdnw`.
  - `script.md` (1.905 từ · 7/7 `gate.py` PASS · 2 vòng phản biện độc lập 0 CHẶN · Hook 34/35 · Compliance Safety 10/10) · `prediction.md` · `seo-en.md` (CHỈ `en-US` L28, 11 chapter đồng bộ giọng thật `148,1 wpm`).
  - Giọng ElevenLabs Quentin `voice/voice.mp3` (`785,3 s = 13:05`, `148,1 wpm`) · `video-map.json` (76 cảnh: 42 V · 20 S · 14 G, `garden_map.py check` PASS 0 cảnh báo) · 49 clip stock thật HD/4K (`_LIBRARY/_inbox/107/`) · 29 ảnh 16:9 đã QC 8/8 (`footage/plates/`) · `thumbnail-a.jpg` / `thumbnail-b.jpg` (+ `-200px.jpg`) · `build/final.mp4` (`293,8 MB` bản nháp ảnh chuyển động 24 fps) · `build/music.wav`.
- **Điểm dừng bàn giao sang acc mới:** User chốt **Phương án A2** (render video AI thật từ Muse trên Goha dùng `khung_mo_dau=true` từ `footage/plates/`, đã đồng ý chạy trước 4 clip mẫu `107-01/03/07/12`) và yêu cầu **kiểm tra & fix lỗi `HTTP 500` trên Goha MCP** trước để dùng ổn định lâu dài. Đọc `scripts/big-idea-107-low-light-plants-in-water/HANDOFF-107.md` để tiếp nối ngay.
