# HANDOFF — big-idea-107-low-light-plants-in-water (13/12/2026 · 18:52)

> Bàn giao nguyên trạng để tiếp tục chạy trên tài khoản/phiên Antigravity mới.
> **Ngôn ngữ:** Chat với user bằng **tiếng Việt** · toàn bộ sản phẩm cho kênh Mỹ (`en-US`, L28) bằng **tiếng Anh**.
> **Bảo mật:** ⛔ Không in, không chép bất kỳ khóa API / OAuth token nào từ `.env`, `.secrets/`, hay `mcp_config.json`.

---

## 1. Tóm tắt toàn bộ việc ĐÃ HOÀN TẤT trong phiên 13/12/2026

### A. Hạ tầng YouTube Analytics & Radar ATS
- Nâng cấp [tools/yt_analytics.py](file:///d:/0002-Team%20A%20Nam/tools/yt_analytics.py) thêm `whoami`, `auth [slug]`, `discover [days]` + guard chống ghi đè file rỗng khi mất mạng; đã chạy live `sync`, `whoami`, `health`, `discover 28`:
  - Kênh: **Senior Garden Guide** (`@seniorgardenguide`, `garden-us-60k`), baseline 28d tới 13/12/2026: `49.219` views · AVD `29,96 %` (`30,0 %` tuần hiện tại) · `median_5d_views = 359` · US `40,2 %` · Smart TV `32,3 %` (AVD `36,8 %`).
  - Video nội bộ kéo chéo #1: **`cTuGnXMSdnw`** (*7 Indoor Plants That Thrive in JUST Water*, 987K views, avg xem 528s).
- Cập nhật báo cáo ATS mới nhất tại `research/trend-ats/20261213/bao-cao-ats.md` và lập lại sổ đề tài `references/so-de-tai.tsv` (234 dòng).

### B. Tập `scripts/big-idea-107-low-light-plants-in-water/` (100% xong tiền kỳ + bản dựng nháp + thumbnail)
- **Title chốt GATE [3] (R3, 53 ký tự):** `7 Low Light Indoor Plants in Water (No Soil, No Bugs)` *(dự phòng Title A: `7 Low-Light Plants in Water (No Soil, No Smell, No Bugs)`)*
- **Phần tiếp theo catalog (C2):** nối 2 chiều End Screen + Info Card với `cTuGnXMSdnw`.
- **Tiền kỳ đã duyệt đủ các GATE:**
  - `pipeline-state.md` (TOPIC GATE 3/3 GO · Thẻ Góc K5 + S5/S6) · `competitor-transcripts/` (4 transcript đối thủ, 10.714 từ)
  - `outline.md` · `research-brief.md` (27 claim `C01–C27` mở trực tiếp từ 11 nguồn Tier-1 & ASPCA + 8 bình luận thật từ `cTuGnXMSdnw`) · `allowed-numbers.json`
  - `hook.md` (Hook A) · `retention-spine.md`
  - `script.draft-markers.md` · `script.md` (`1.905` từ TTS · **PASS 7/7 `gate.py` `chot-gate-3`, 0 FAIL, 0 cảnh báo** · `0,10 %` 6-gram đối thủ · `E7` 66% rút gọn, 6 thành ngữ)
  - Phản biện kép 2 vòng độc lập: `phan-bien-v1.md` → `phan-bien-v2.md` (**0 CHẶN · Hook 34/35 · Compliance Safety 10/10 · Title↔60s 9/10 · Thumbnail PA1 9/10**)
  - `prediction.md` (Bước 3.5) · `seo-en.md` (Bước 4a, **CHỈ `en-US` L28**, đã đồng bộ đủ **11 mốc `⏱️ CHAPTERS` theo giọng thu thật** `148,1 wpm`).
- **Giọng đọc ElevenLabs (ĐÃ XONG — không thu lại):**
  - `voice/voice.mp3` · `voice/voice.srt` · `voice/voice.words.json` (cache ở `voice/chunks/`)
  - Giọng **Quentin** (`Aa6nEBJJMKJwJkCx8VU2`) · **`785,3 giây` (`13:05`)** · `1.938` từ · **`148,1 wpm`** · khoảng lặng lớn nhất `1,30s` · `script_lint.py --wpm 148.1` **PASS 0 lỗi, 0 cảnh báo**.
- **Thumbnail PA1 & PA2 (ĐÃ XONG & QC Ở 200PX):**
  - `thumbnail-prompts.md` · `thumb107.py` (Pillow L29)
  - `thumbnail-a-clean.png` → **`thumbnail-a.jpg`** (`CLOUDY JAR?` / `CLEAN WHITE ROOTS`, Before→After ❌/✅) + `thumbnail-a-200px.jpg`
  - `thumbnail-b-clean.png` → **`thumbnail-b.jpg`** (`ROTTING ROOTS?` / `CLEAN JAR FIX`, tay `@TAY_A` + lọ đục góc trái) + `thumbnail-b-200px.jpg`
- **Bản đồ hình, Stock thật & Thẻ bảng phấn (ĐÃ XONG):**
  - `video-map.json` (`76` cảnh: `42` AI `V` · `20` stock `S` · `14` thẻ `G`, `garden_map.py check` **PASS 0 FAIL, 0 cảnh báo**, đã sửa tất cả thẻ `vs` dùng `"mid": "VS"` không tràn khung)
  - `footage/build_map107.py` · `footage/render_plan107.py` · `footage/render-plan.json` (**73 clip 10s 16:9**) · `ai-clip-prompts.md`
  - **49 clip stock thật HD/4K** (Pexels/Pixabay) đã soi contact sheet (`footage/sheets/sheet_01..03.jpg`) và tải xong vào `_LIBRARY/_inbox/107/` (`footage/picks.json` + `footage/picks-resolved.csv`)
  - **29 ảnh mở đầu 16:9 đã QC 8/8** (đồng nhất 7 loài + bàn tay áo len kem `@TAY_A` + bếp Mỹ, 0 mặt, 0 chữ) đã sao lưu sẵn trong **`footage/plates/`** (contact sheet QC tại `footage/plates-qc/plates_sheet.jpg`).
  - **Bản dựng nháp sẵn có (từ 29 ảnh 16:9 chuyển động 24 fps + 49 stock + 14 thẻ):**
    - `D:\0002-Team A Nam\_LIBRARY\_inbox\107\ai\` hiện chứa 73 clip 10s 24fps dựng từ ảnh (`footage/render_plates_107.py`)
    - `build/final.mp4` (`293,8 MB`, đủ `13:05`, 244 shot, 19 chữ, −14 LUFS + `amb_kitchen_winter` + foley + woosh)
    - `build/music.wav` (62s acoustic tự tạo `--seed 107`, chưa trộn vào `final-music.mp4` vì user chọn thay sang video Muse thật trước).

---

## 2. Quyết định user ĐÃ CHỐT & Điểm đang dừng (BẮT ĐẦU TỪ ĐÂY)

- **User đã chốt:**
  1. **Phương án A2 — Render video AI thật từ Muse trên Goha** dùng **`khung_mo_dau=true`** từ các ảnh đã QC (`footage/plates/`), để thay lớp ảnh đẩy-zoom thành video AI chuyển động thật rồi ghép lại `build/final-music.mp4`.
  2. **Đã đồng ý chạy trước 4 clip mẫu A2** (tối đa 4 lượt Muse): `107-01`, `107-03`, `107-07`, `107-12`.
  3. **Mục tiêu ưu tiên đầu tiên khi mở phiên mới:** **Kiểm tra & fix triệt để lỗi `HTTP 500: Internal Server Error` của Goha MCP (`muse_*` / `ban_do`)** vì Goha còn dùng lâu dài cho các tập sau, rồi chạy 4 clip mẫu A2 → QC → lô 69 clip còn lại → dựng lại `build/final-music.mp4` → `garden_qc_motion.py` → Checklist `[5P]`.

---

## 3. Chẩn đoán kỹ thuật lỗi Goha HTTP 500 (đã đo được tới 18:50)

### Hiện trạng Goha Flow Studio (`D:\GOHA\GOHA.exe`, API `http://127.0.0.1:48322/api/v1`)
- **Đang chạy bình thường (HTTP 200):**
  - `get_health` (`bridgeUp: true`, `generationReady: true`, 4 extension clients: 1 ULTRA `thu…@gmail.co·a575`, 1 PRO, 2 FREE)
  - `tai_khoan_tong`: **22/22 tài khoản Muse sẵn sàng** (`canSua: 0`, `coAn: 0`), 1/1 Flow ULTRA, 1/1 Vids ULTRA
  - `tac_vu_liet_ke`, `list_jobs`, `list_assets`
  - `luot_bat_dau`: đã mở Lượt **`L-628654`** (*Garden US #107 — 7 Low Light Plants in Water (Muse A2)*, hiện `0/4` job, chưa tốn lượt Muse nào)
  - `import_asset`: đã nhập sẵn 4 ảnh mở đầu vào `Out` của Goha: `107-01-plate.jpg`, `107-03-plate.jpg`, `107-07-plate.jpg`, `107-12-plate.jpg`.
- **Đang chạy thật trên Tab Tác vụ Goha (19:52–19:54 · Lượt `L-628654` · đã giải mã xong lỗi 500!):**
  - **Mẹo fix lỗi 500 đã kiểm chứng thành công 4/4:** Gọi 1 lệnh làm nóng `get_health` trước → gọi tuần tự `muse_video(xac_nhan=false)` rồi `xac_nhan=true` liền mạch trong vài giây (1 lệnh/lần, không gọi song song; nếu pha 1 báo 500 nhất thời thì gọi lại pha 1 với khóa mới — không tốn lượt). Nên đặt `chong_tinh=false` kèm mô tả chuyển động cụ thể trong `mo_ta` để tránh Muse tự chèn câu "character turning/walking" gây lộ mặt.
  - **4 clip mẫu A2 đã gửi thành công (lưu trong `footage/batch-progress.json`):**
    - `107-01` (`107-01-plate.jpg`): `job_79dea1e6498a`
    - `107-03` (`107-03-plate.jpg`): `job_0ecc28611c53`
    - `107-07` (`107-07-plate.jpg`): `job_9dd774f154ab`
    - `107-12` (`107-12-plate.jpg`): `job_54ba6ce1baa3`
- **Các bước kế tiếp sau khi 4 clip mẫu xong (~3–5 phút):**
  - Tải 4 clip mẫu về (`get_job_results` → `download_job_result` hoặc chép từ `D:\GOHA\out\`) → QC dải khung 1s/khung bằng mắt (0 mặt người, 5 ngón tay, đúng loài, không chữ) → báo user duyệt rồi gửi lô **69 clip còn lại** trên 21 tài khoản Muse khoẻ (đã có đủ 29 ảnh đầu khung tại `footage/plates/`).

### Lưu ý QUAN TRỌNG từ `HANDOFF.md` cũ (mục 2 & mục 6 — đã từng gặp ở tập 104!)
1. `HANDOFF.md` dòng 19 & 49 ghi sẵn 2 mẹo lịch sử:
   - *«HTTP 500 ở pha 2 → làm lại pha 1 với khoá mới (`…b`, `…c`); trước khi gửi lại kiểm `tac_vu_liet_ke` xem job có được tạo không.»*
   - *«Mẹo Muse: lệnh đầu tiên của mỗi đợt gọi song song hay báo HTTP 500 (không tạo job, không tốn lượt) → đặt một lệnh lấy ước tính miễn phí lên đầu đợt.»*
   - *«Lúc bàn giao `muse_trang_thai` trả HTTP 500»* (đây là lỗi có sẵn trên bản Goha cũ chứ không chỉ mới xuất hiện hôm nay).
2. So sánh với job `job_92ab09c0c822` (chạy thành công với `khung_mo_dau` từ Màn Muse hôm nay 13/12):
   - `anhThamChieu` trong job chạy thành công là **`muse/_anh-khach/<id>.png`** (file `.png` nằm trong thư mục con `muse/_anh-khach/`), còn chúng ta truyền `107-01-plate.jpg` ở gốc `Out` (file `.jpg`).
   - `job_c54ec2357527` chạy thành công từ `Agent · antigravity` lúc 14:06 hôm nay (Lượt `L-de62aa`) dùng **`muse_chat` không có `anh_tham_chieu`**, `account` chỉ định (`m1z5h0bhoge-fextemp-com`), `giay: 10`.
3. **Hướng kiểm tra & fix lỗi Goha đầu tiên ở phiên mới:**
   - Gọi `D:\GOHA\GOHA.exe` hoặc kiểm tra mã nguồn / log lỗi `stderr` (xem Goha có mã nguồn ở `Z:\APP GOHA\` hay chỉ bản đóng gói `D:\GOHA\`), kiểm tra endpoint nào trên `127.0.0.1:48322` ném exception gì (không in `GOHA_API_KEY`!).
   - Thử khoanh vùng (0 credit, `xac_nhan=false`):
     1. Kiểm tra `muse_video` không có `anh_tham_chieu` vs có `anh_tham_chieu` dạng `.png` trong `muse/_anh-khach/`.
     2. Kiểm tra có cần mở lại Lượt mới (`luot_bat_dau`) sau khi App Goha restart hay không (vì sau restart Goha, tiến trình `GOHA.exe mcp` của Antigravity vẫn giữ session cũ).
     3. Kiểm tra xem trên máy có tồn tại tiến trình `GOHA.exe` mồ côi giữ cổng `48322` hay xung đột `sqlite` lock không (`Get-Process` trong sandbox không thấy process ngoài sandbox → chạy với `BypassSandbox: true` nếu cần kiểm tra!).

---

## 4. Checklist các bước hoàn tất tập `107` sau khi Goha Muse chạy ổn

1. **Chạy 4 clip mẫu A2 trên Goha Muse** (`107-01`, `107-03`, `107-07`, `107-12`) với ảnh mở đầu từ `footage/plates/` (`khung_mo_dau=true`, `giay=10`, `khung="16:9"`, `khong_chu=true`, `chong_tinh=true`, luôn gọi tuần tự hoặc đặt 1 lệnh kiểm trước đợt, không tự retry mù khi lỗi).
2. **Tải 4 clip mẫu về & QC 8 điểm bằng mắt** (dải khung 1s/khung kiểm 0 mặt người, 5 ngón tay, đúng loài, không chữ). Đạt → báo user và chạy lô **69 clip còn lại** trên 22 tài khoản Muse (ghi map `file -> job_id` vào `footage/batch-progress.json`).
   - *(Ghi chú: nếu thay ảnh→video trong `D:\0002-Team A Nam\_LIBRARY\_inbox\107\ai\`, hãy chuyển 73 clip ảnh-chuyển-động hiện tại sang `_LIBRARY/_inbox/107/_ai_plates_backup/` trước để làm dự phòng cho bất kỳ cảnh nào Muse từ chối!)*
3. **Dựng lại video cuối cùng bằng `garden_cut.py`:**
   ```powershell
   python -X utf8 tools/garden_cut.py plan scripts/big-idea-107-low-light-plants-in-water/video-map.json --ai-dir "D:\0002-Team A Nam\_LIBRARY\_inbox\107\ai"
   # Nếu render tuần tự hay bị ngắt restart nền, xóa build/parts cũ rồi chạy bộ dựng song song 4 luồng:
   python -X utf8 scripts/big-idea-107-low-light-plants-in-water/footage/render_final_107.py
   ```
4. **Trộn nhạc nền 0–60s (`build/music.wav` đã tạo sẵn):**
   ```powershell
   python -X utf8 tools/garden_music.py mix scripts/big-idea-107-low-light-plants-in-water/build/final.mp4 scripts/big-idea-107-low-light-plants-in-water/build/music.wav --vol 0.09 --end 60 --fade 4
   ```
5. **QC chuyển động & màu bắt buộc (bible 14.2):**
   ```powershell
   python -X utf8 tools/garden_qc_motion.py scripts/big-idea-107-low-light-plants-in-water/build/final-music.mp4 --shotlist scripts/big-idea-107-low-light-plants-in-water/footage/shotlist.csv --clips "D:\0002-Team A Nam\_LIBRARY\_inbox\107\ai"
   python -X utf8 tools/garden_look.py measure scripts/big-idea-107-low-light-plants-in-water/build/final-music.mp4
   ```
6. **Hoàn tất `[5P]` Checklist trước Public** trong `pipeline-state.md`:
   - `ALTERED_CONTENT: YES` (L34 — bắt buộc tích Altered/synthetic content trong YouTube Studio).
   - Khóa **`en-US` duy nhất** (L28 — tắt Auto-dubbing & mọi Localization ngoài Mỹ).
   - Gắn End Screen + thẻ 2 chiều nối với `cTuGnXMSdnw` (C2).
   - Giữ cặp thumbnail **`thumbnail-a.jpg`** (PA1 render chính) + **`thumbnail-b.jpg`** (PA2 Test & Compare).

---

## 5. Câu lệnh dán nhanh cho phiên / tài khoản mới

```text
Đọc toàn bộ file `scripts/big-idea-107-low-light-plants-in-water/HANDOFF-107.md` và `HANDOFF.md` (mục 6–7).
Tiếp tục tập `big-idea-107-low-light-plants-in-water` từ Bước 3–4 trong HANDOFF-107:
1) Kiểm tra và xử lý dứt điểm lỗi HTTP 500 trên Goha MCP (`muse_*` / `ban_do`) — lưu ý kiểm tra nguồn lỗi thực sự trước khi gửi job.
2) Khi Goha Muse chạy ổn, gửi 4 clip mẫu A2 (`khung_mo_dau=true` từ `footage/plates/`), QC 8 điểm rồi chạy tiếp lô 69 clip còn lại, dựng `build/final-music.mp4`, chạy `garden_qc_motion.py` và hoàn tất checklist `[5P]`.
```
