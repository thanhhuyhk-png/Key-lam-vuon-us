# Garden Doc Visual Bible v1 — Quy trình phân cảnh & chuẩn hình ảnh Garden US

> Soạn 30/11/2026 · nâng cấp từ quy trình phân cảnh V4.0 của kit Edo (`E:\002.goha-japan-xua-kit`, P2 visual-first + P4 storyboard 12 hạng mục) cho khán giả làm vườn Mỹ 35–60+ (lõi 60–80), xem nhiều trên Smart TV.
> Phạm vi: mọi video Garden US từ big-idea-103 trở đi. Áp ở bước **lập bản đồ hình** (`garden-video-map`), chọn stock, viết prompt AI, dựng (`garden_cut.py`) và QC.
> Cập nhật 30/11/2026 (user): cho phép lộ người T1–T3 · thêm thẻ dữ liệu (mục 12) · khoá cứng & tối ưu shot thật (mục 13) · giọng ElevenLabs + dựng tự động (mục 14) · chuyển agent theo token (mục 15).
> **Sửa luật 30/11/2026 (user chốt):** stock thật chỉ **phụ hoạ**, không cần đúng loài; cảnh thiếu stock dùng **video AI** (Goha Pro) để làm nhanh. (mục 0, 7.1, 8.1, 8.3, 13.1 đã sửa)
> Thứ tự ưu tiên khi luật xung đột: **chính sách YouTube & L11 (không bịa) → `channel.config.json` → file này → thói quen dựng cũ.**
> Trạng thái: **TEST 3 video** (103 là video đầu). Chấm lại bằng retention phút 0–1 và 4–6, CTR, bình luận chê AI.

---

## 0. Ba nguyên tắc gốc

1. **Mỗi câu dữ kiện có một shot chứng minh.** Câu có mã `C..` trong `script.draft-markers.md` → phải có hình thấy được đúng điều đó (rễ 1 inch, nước chỉ chạm đáy, 3 cành/chậu). Không có hình đúng → dùng đồ hoạ, không dùng hình gần đúng.
2. **AI dựng chính, stock thật phụ hoạ** (Sửa luật 30/11/2026 (user chốt):** stock thật chỉ **phụ hoạ**, không cần đúng loài; cảnh thiếu stock dùng **video AI** (Goha Pro) để làm nhanh). Có clip thật hợp cảnh thì dùng; thiếu thì video AI, không cần tìm tới đúng loài. Vẫn giữ: hình không được **trái** lời đọc, không bịa kết quả mà kịch bản không nói, đúng hình dạng loài khi AI vẽ (khoá 8.4).
3. **Một gói máy quay ảo cho cả kênh.** Stock lấy từ nhiều người quay, AI từ nhiều model — nên kênh cần một «máy quay chung» để chọn, viết prompt và chỉnh màu về cùng một vẻ. Mục 2–3 là gói đó.

Tên phong cách nội bộ: **«American Garden Doc»** — trung thực · ấm · chạm được bằng tay. ⚠️ Không ghi tên thương hiệu truyền hình/tạp chí nào (National Geographic, PBS…) vào prompt, mô tả hay thumbnail: đó là thương hiệu, dễ bị hiểu là mạo danh. Mô tả bằng chữ kỹ thuật bên dưới.

---

## 1. Điều khán giả Mỹ 35–80 trên Smart TV thưởng cho hình (căn cứ để chọn luật)

| Thấy | Vì sao giữ chân | Luật suy ra |
|---|---|---|
| Bàn tay thật làm việc thật | Cảm giác «người thật chỉ mình làm», chống cảm giác AI | Tay xuất hiện ở ≥ 55 % shot có thao tác (mục 5) |
| Cận cảnh đủ nét để «đếm được» (đốt cành, rễ, nụ) | Người lớn tuổi muốn thấy rõ để làm theo; TV 55–65″ phóng to mọi lỗi | Macro f/8–f/11, giữ hình ≥ 3 s (mục 2, 6) |
| Màu xanh lá thật, trắng sạch, nắng ấm | Màu neon hay xanh-cam Hollywood bị đọc là «quảng cáo / AI» | Mục 3: rào sắc độ xanh lá, cấm teal-orange |
| Nhà, bếp, hiên, vườn **kiểu Mỹ** | Người xem tự thấy «nhà mình»; đồ châu Âu / châu Á làm vỡ niềm tin | Mục 4: thư viện bối cảnh + danh sách cấm |
| Nhịp bình tĩnh nhưng không đứng yên | Kênh có vùng rơi 40–55 s và phút 4–6 | Giữ hợp đồng nhịp Garden, thêm «hero hold» (mục 6) |

---

## 2. Gói máy quay ảo (Virtual Camera Package)

Dùng cho cả 3 việc: **lọc stock** (clip có giống được quay bằng gói này không), **viết prompt AI** (gọi đúng tên ống kính, khẩu, góc), **QC** (mục 10).

### 2.1 Định dạng
- Timeline **1920×1080 · 30 fps** (khớp `garden_cut.py`: W 1920 · H 1080 · FPS 30). Xuất bản 1080p; nguồn 4K được crop tới 150 %.
- Nguồn ưu tiên **4K 30 fps hoặc 60 fps** (60 → slow motion 50 % cho cảnh rót nước, tưới). 24/25 fps chỉ nhận cho shot tĩnh hoặc chuyển động rất chậm (tránh giật khi conform).
- Shutter tương đương 180° (chuyển động mờ tự nhiên); loại clip nhoè sọc, rolling-shutter lắc.
- Look thân máy trong prompt: `full-frame digital cinema camera, natural color science, 14 stops of dynamic range, gentle highlight roll-off`.

### 2.2 Bộ 5 ống kính
| Ống | Dùng cho | Khẩu | Khoảng cách | Ghi chú |
|---|---|---|---|---|
| **24 mm** | Toàn cảnh: hiên nhà, sân sau, vườn, nhà kính | f/5.6–f/8 | 3–6 m | Giữ thẳng đường chân trời; không méo cạnh |
| **35 mm** | Bối cảnh làm việc: bàn bếp, bàn chậu | f/4–f/5.6 | 1–2 m | Thấy tay + đồ nghề + một phần cửa sổ |
| **50 mm** | Tay làm việc ngang tầm mắt người ngồi | f/4 | 60–90 cm | Shot «chỉ mình làm» mặc định |
| **85 mm** | Chi tiết tay, nền nén mềm | f/4–f/5.6 | 1–1,5 m | Tách chủ thể không cần xoá phông |
| **100 mm macro** | Đốt cành, rễ, nụ, hạt, đất | f/8–f/11 | 15–30 cm | Đủ nét cả vật — **cấm** một sợi nét mỏng còn lại mờ |

Cấm: mắt cá (fisheye), góc siêu rộng < 20 mm trong nhà, xoá phông f/1.4–f/2 kiểu TVC (TV to sẽ lộ viền AI), lens flare giả.

### 2.3 Góc máy
- **Mặc định:** ngang tầm mắt người **ngồi ở bàn làm việc** (~90 cm), nghiêng xuống 15–25°.
- **Top-down 90°** (flat-lay) cho các bước bày đồ, đếm, so sánh — dễ đặt đồ hoạ lên.
- **Góc thấp 10–15°** cho «cây anh hùng» (cây mẹ đang nở, luống rau sum suê).
- Cấm: nghiêng khung (dutch), góc nhìn từ trần nhà trong cảnh có người, góc POV mắt người (lộ mặt / vai lạ).

### 2.4 Chuyển động máy (tỷ lệ cả video)
| Kiểu | Tỷ lệ | Dùng |
|---|---|---|
| Khoá máy «thở» (tĩnh, rung cực nhẹ) | 40 % | Mặc định cho tay làm việc và macro |
| Slider đẩy vào chậm (≤ 5 % khung trong cả shot) | 20 % | Lúc đưa ra dữ kiện, mở loop |
| Slider ngang chậm | 15 % | Lướt hàng chậu, luống rau |
| Top-down tĩnh | 10 % | Bước bày đồ, đếm |
| Gimbal đi vào chậm | ≤ 10 % | Chỉ toàn cảnh mở phần (sân, hiên) |
| Rack focus (chuyển nét) | ≤ 5 % | Chỉ stock thật — **không** giao cho AI |
Cấm: whip-pan, zoom giật, drone trong cảnh nhỏ. Drone chỉ cho toàn cảnh trang trại/vườn lớn, ≤ 2 shot/video, từ stock.

---

## 3. Màu & ánh sáng

### 3.1 Đích chỉnh màu (đo trên khung 1080p, Smart TV + mobile)
| Thông số | Ban ngày | Golden hour | Nội thất mùa đông |
|---|---|---|---|
| Nhiệt màu | 5400–5600 K (+ ấm nhẹ 150–200 K) | 3800–4500 K ven sáng | cửa sổ 5600 K + đèn 2800–3200 K |
| Độ sáng trung bình (luma) | 105–135 | 90–120 | 85–115 |
| Sàn đen (p2) | 14–20 — **không** bóp đen (TV người lớn tuổi mất chi tiết) | 12–18 | 12–18 |
| Điểm sáng (p98) | ≤ 235 | ≤ 230 | ≤ 225 |
| Bão hoà | trung bình; xanh lá **không** vượt da tay | ấm hơn, vàng mật | thấp hơn; điểm đỏ/hồng là nhấn |
| Rào xanh lá | hue lá 85–115°; cấm ám vàng chanh hoặc xanh ngọc | | |
| Da tay | nằm trên vạch tông da (vectorscope ~123°) | | |
Cấm: teal-orange, sepia, HDR «giòn», làm mờ halo, viền sáng xanh. Video AI phải chỉnh về đúng bảng này trước khi dựng.

### 3.2 Bốn bảng màu theo mùa (khoá moodboard; 60-30-10)
| Mùa | 60 % nền | 30 % chủ thể | 10 % nhấn | Dùng |
|---|---|---|---|---|
| **Xuân** | `#E9EDE3` trời nhạt · `#6B5B45` đất ẩm | `#5E8C4A` mầm non | `#F2C14E` hoa vàng | gieo hạt, luống mới |
| **Hè** | `#F3E6C8` nắng · `#4A3A2A` đất | `#3F7A3A` lá già | `#C8362D` cà chua | thu hoạch, tưới |
| **Thu** | `#E8D9BD` cỏ khô · `#5A4632` gỗ | `#8A5A2B` lá nâu | `#D9822B` bí, lá phong | thu, dọn vườn |
| **Đông / lễ** | `#E9E2D3` tường, khăn · `#5A4632` gỗ bàn | `#2E5E3A` cây trong nhà | `#C2185B` hồng hoa / `#A3262A` nơ đỏ | cây trong nhà, quà |
Quần áo (mục 5) lấy màu trong bảng mùa, **không** trùng sắc xanh lá của cây.

### 3.3 Ba look dựng (thay cho LUT khi chưa có file `.cube`)
- `GD-Day-Natural`: nắng cửa sổ trung tính, rào xanh lá chặt.
- `GD-Golden-Hour`: ven sáng sau lưng cây (lá trong suốt), ấm, bóng mềm.
- `GD-Holiday-Interior`: cửa sổ lạnh + đèn ấm hậu cảnh, nhấn đỏ/hồng.
Ba look đã thành bộ lọc ffmpeg trong `tools/garden_look.py` (áp tự động khi `garden_cut.py render`). Đo lần đầu 30/11: lá xanh dịu đi rõ, nhưng hơi nhạt — xem bản xem trước 103 rồi chỉnh số trong file đó.

### 3.4 Ánh sáng mẫu
1. **Cửa sổ bên 45°** (mặc định nội thất): sáng từ trái khung, khăn/tường trắng hắt lại phía phải.
2. **Ven sáng sau lưng** (golden hour ngoài trời): lá sáng viền, trời không cháy.
3. **Trời âm u mềm** (macro ngoài trời): không bóng gắt, màu thật nhất.
4. **Đèn ấm thực tế** (mùa đông): đèn bàn / đèn treo vàng ở hậu cảnh, **không** làm nguồn chính cho tay.

---

## 4. Thư viện bối cảnh Mỹ (Set Library)

Mỗi video chọn **1 bối cảnh chính + 2 phụ**, khoá trong `@BG_*`. Bối cảnh phải khớp mùa và vùng khí hậu mà kịch bản nói (USDA zone).

| Mã | Bối cảnh | Phải thấy (chọn 3–5) | Hợp với |
|---|---|---|---|
| `SET_KITCHEN` | Bếp nhà nông Trung Tây | bàn gỗ butcher-block, bồn sứ trắng, cửa sổ ô kính treo cây, tường ván trắng (shiplap), lọ thuỷ tinh mason, khăn caro | cây trong nhà, giâm cành, hạt giống |
| `SET_PORCH` | Hiên sau / hiên lưới | sàn gỗ sơn, lan can, ghế gỗ, bình tưới mạ kẽm, chậu đất nung | cây chậu, nghỉ chương |
| `SET_SHED` | Nhà kho chậu / bàn ươm | bàn gỗ cũ, khay ươm, bao đất (không nhãn chữ), dụng cụ cán gỗ treo tường, xô kẽm | ươm, trộn đất, nhân giống |
| `SET_RAISED` | Luống nâng sân sau | ván tuyết tùng, lối sỏi/vỏ gỗ, hàng rào gỗ, lưới gà | rau, luống |
| `SET_HOOP` | Nhà màng / nhà kính nhỏ | khung vòm, màng nilon mờ, kệ khay | gieo sớm, mùa đông |
| `SET_ROW` | Ruộng hàng nông thôn (Iowa / Ohio) | hàng thẳng, đất nâu, chân trời có vựa đỏ / silo xa | thu hoạch, khoai, bắp |
| `SET_CELLAR` | Hầm / kho thực phẩm | kệ gỗ, thùng gỗ, lọ đóng hộp (không nhãn) | trữ đông, root cellar |
| `SET_YARD` | Sân trước ngoại ô | bãi cỏ, luống hoa cạnh lối đi, hộp thư | cỏ, hoa, cây bụi |

**Biến thể vùng:** Bắc (tuyết, phong, gỗ sồi) · Nam (hiên rộng, cây mộc lan, nắng gắt) · Tây Bắc Thái Bình Dương (rêu, mưa phùn, tuyết tùng) · Tây Nam (đất đỏ, chậu gốm, xương rồng thật). Chỉ dùng biến thể khi kịch bản nói vùng đó.

**Cấm (danh sách «vỡ niềm tin»):** ổ điện/công tắc kiểu châu Âu hay Anh · nhãn đơn vị mét · nhà gạch dãy kiểu Anh · kiến trúc châu Á · cây nhiệt đới ngoài vùng kịch bản · logo, nhãn hiệu, chữ trên bao bì · bếp tối giản hiện đại bóng loáng · đồ nhựa màu chói · trang trí Giáng sinh trong video không phải mùa lễ.

---

## 5. Tủ đồ & cách lộ người (faceless)

### 5.1 Ba mức lộ người (không bao giờ có mặt) — ✅ user chốt 30/11/2026: cho phép T1–T3
| Mức | Thấy | Tỷ lệ gợi ý |
|---|---|---|
| **T1 — Tay** (mặc định) | bàn tay + cẳng tay, tay áo | 55–65 % shot có người |
| **T2 — Thân không đầu** | từ vai/ngực xuống, đứng ở bàn hoặc quỳ ở luống | 20–30 % |
| **T3 — Sau lưng / xa** | đi trong vườn từ sau lưng, bóng ở cửa | ≤ 10 %, không bao giờ quay mặt về máy |
Cấm: mặt, nửa mặt, phản chiếu mặt trong kính/cửa, nhép miệng. (Khớp `visual_rules` và thumbnail: «no face».)

### 5.2 Hai «người làm vườn» cố định (khoá `@TAY_*`, giữ suốt series)
- **`@TAY_A` — bà ~60–70 tuổi:** tay gầy, gân nhẹ, móng ngắn sạch, một nhẫn trơn (tuỳ chọn, giữ cố định). Đông: áo len đan vặn thừng màu kem `#E9E2D3` hoặc nâu đỏ `#8A3B2E`. Hè: áo sơ mi vải chambray xanh nhạt, xắn tay. Tạp dề vải bố màu cát.
- **`@TAY_B` — ông ~60–70 tuổi:** tay to, da nắng, đốt ngón thô. Áo flannel caro đỏ-đen **trầm** (không đỏ tươi), áo khoác vải bố màu nâu vàng (chore coat), găng da làm vườn. Hè: áo thun trơn xám/xanh denim.
- Mỗi video chọn 1 người chính (khớp chủ đề: bếp/cây trong nhà → `@TAY_A`; luống/đồ nặng → `@TAY_B`). **Không đổi tay áo giữa các shot cùng một phần.**
- Tay **sạch** trong bếp; **có chút đất ở đầu ngón** khi làm luống/trộn đất — đúng việc đang làm.

### 5.3 Cấm trong tủ đồ
logo, chữ in trên áo · màu neon · đồ thể thao (athleisure) · mũ cao bồi, khăn cổ cao bồi, khoá thắt lưng to (lệch luật giọng L26 «không cao bồi») · áo cùng màu xanh lá với cây · găng nitrile y tế xanh.

---

## 6. Ngữ pháp phân cảnh

### 6.1 Chuỗi 5 shot «chứng minh» (Garden Proof Sequence)
Mỗi bước trong kịch bản đi qua tối đa 5 shot, theo thứ tự:
1. **Ở đâu** — 24/35 mm, bối cảnh (≤ 1 lần mỗi phần, không lặp mỗi bước).
2. **Cái gì** — 35/50 mm, đồ nghề + cây trên bàn.
3. **Làm thế nào** — 50/85 mm, tay làm **một** động tác.
4. **Bằng chứng** — 100 mm macro, chi tiết khớp mã `C..` (giữ ≥ 3 s).
5. **Vì sao / kết quả** — đồ hoạ bảng phấn hoặc shot kết quả **thật** (stock).
Phần ngắn được rút còn 3–2–4 hoặc 2–3–4. Không bao giờ bỏ bước 4 khi câu có mã `C..`.

### 6.2 Luật nối
- **Cắt theo động tác:** cắt khi tay đang chuyển động, không cắt lúc tay đứng yên giữa chừng.
- **Nối khớp hình (match-cut):** cốc nước → chậu đất · cành trong tay → cành trong cốc · lịch → cửa sổ đổi mùa. ≥ 3 lần/video.
- **Luật 180° ở bàn làm việc:** máy luôn ở phía trước bàn; tay vào khung từ cùng một phía trong một phần.
- **Hướng màn hình = thời gian:** trái → phải là «đi tới» (tháng 12 → tháng 2 → mùa xuân).
- **Cỡ cảnh xoay vòng:** không 3 shot cùng cỡ liên tiếp; không 2 macro liên tiếp trừ khi so sánh.
- **Mở loop bằng hình:** câu gieo loop đi kèm shot «chưa trả lời» (cành treo trên mặt nước, có `?`); câu trả loop đi kèm macro trả lời.

### 6.3 Nhịp (giữ hợp đồng nhịp Garden, thêm ngoại lệ có kiểm soát)
- Hợp đồng gốc (`templates/video-assembly.template.md`): 0–1′ avg ≤ 2,2 s · 1–3′ avg ≤ 3,0 s · sau 3′ avg ≤ 3,5 s · clip stock < 4 s.
- **Quy tắc chống lặp hình ảnh (chốt 16/12/2026 — khóa cứng trong `garden_cut.py` & `garden_map.py`):** **Mỗi file clip/hình chỉ được dùng TỐI ĐA `2` lần trong toàn video (`max_uses_per_clip <= 2`), tuyệt đối `0` lặp file liền kề**, và không lặp cùng file trong vòng `60 giây`.
- **Quy tắc chống tiếng ù TTS (chốt 16/12/2026 — khóa cứng trong `eleven_voice.py`):** Chia đoạn thu ElevenLabs tối đa `--max-chars 1350` (~80–90s/lần) và chạy tự động `check_chunk_hum()` trên từng đoạn để chặn tuyệt đối lỗi ElevenLabs tự sinh tiếng ù trầm dạng organ ở đoạn đọc dài.
- **Ngoại lệ «hero hold»:** shot bằng chứng macro (bước 4) được giữ **3–6 s**, ≤ 1 lần mỗi 45 s. Thẻ đồ hoạ ≥ 9 s như template.
- Phá nhịp mỗi ≤ 45 s: đổi bối cảnh, đổi cỡ cảnh mạnh, hoặc thẻ đồ hoạ.

---

## 7. Nguồn hình & cách chọn stock

### 7.1 Tỷ lệ mục tiêu (cả video)
| Nguồn | Tỷ lệ | Không được dùng cho |
|---|---|---|
| Video AI (Goha Pro) | **40–65 %** (nguồn chính) | cảnh trái lời đọc; mặt người |
| Stock thật + `_LIBRARY` | **20–40 %** (phụ hoạ, không cần đúng loài) | — |
| Đồ hoạ code (bảng phấn, sơ đồ, lịch) | **12–20 %** | — |
| Ảnh AI + chuyển động nhẹ (Ken Burns) | khi video AI lỗi | — |
_(Tỷ lệ cũ stock 55–65 % / AI ≤ 25 % bỏ từ 30/11/2026 — Sửa luật 30/11/2026 (user chốt):user chốt.)_
Một clip ≤ 2 lần trong cả video (đếm cả khi cắt khác đoạn) · không dùng clip đã dùng ở 3 video gần nhất (`--exclude`).

### 7.2 Thang chấm stock — Stock Fit Score /10 (nhận khi ≥ 8, bằng chứng = **nhìn ảnh tổng hợp**, không tin từ khoá)
1. Hợp chủ đề cây/thao tác (2 điểm) — từ 30/11/2026 không bắt đúng loài; chỉ loại khi hình **trái** lời đọc
2. Bối cảnh kiểu Mỹ, không vật «vỡ niềm tin» mục 4
3. Ánh sáng chỉnh được về look mục 3
4. ≥ 1080p, khuyến khích 4K
5. 30/60 fps (hoặc 24/25 nếu shot tĩnh)
6. Ổn định, không rung tay, không nhoè
7. Không mặt, không logo, không chữ
8. Động tác trong clip khớp **động từ** của câu đọc
9. Đủ dài để cắt (≥ 5 s nguồn)

### 7.3 Từ khoá tìm stock (thêm vào `q` của `video-map.json`)
Ghép: `<loài/vật> + <động tác> + <bối cảnh> + <ánh sáng>` — ví dụ `christmas cactus cutting hands kitchen window`, `rooting cuttings glass water macro`, `terracotta pot potting soil hands`. Thêm `close up` / `macro` / `top view` theo cỡ cảnh cần.

---

## 8. AI: khi nào, prompt thế nào

### 8.1 Được dùng
Mọi cảnh không có stock hợp (từ 30/11/2026, Sửa luật 30/11/2026 (user chốt):** stock thật chỉ **phụ hoạ**, không cần đúng loài; cảnh thiếu stock dùng **video AI** (Goha Pro) để làm nhanh). Không cần tìm hết cụm từ trước. Render bằng tài khoản **Goha Pro**, qua cổng hai pha của Goha (báo ước tính, user bấm xác nhận trên app).

### 8.2 Khung prompt ảnh (keyframe / ảnh tĩnh)
```text
[SUBJECT — đúng loài, khoá hình dạng ở 8.4] [ACTION — một trạng thái, không chuỗi động tác],
set in [SET từ mục 4, liệt kê 3 vật phải thấy], [SEASON palette từ mục 3.2],
[LIGHT recipe từ 3.4], shot on a full-frame digital cinema camera with a [LENS từ 2.2] lens at [f-stop],
[ANGLE từ 2.3], natural color science, true-to-life greens, clean whites, soft lifted shadows,
documentary realism, fine natural texture.
Hands: [@TAY_A / @TAY_B wardrobe nguyên văn mục 5.2], five natural fingers, relaxed grip anchored on [vật neo].
Keep the lower 18% of the frame uncluttered.
STRICTLY NO TEXT, no letters, no numbers, no labels, no logos, no watermark.
Negative: no face, no head, no reflection of a face, no European power outlets, no metric labels,
no plastic look, no oversaturated neon green, no teal-and-orange grade, no shallow f/1.4 blur, no fisheye,
no extra fingers, no distorted hands, [negative riêng của loài từ 8.4].
```

### 8.3 Luật chuyển động cho video AI (chống sai lệch)
1. Một shot = **một** chuyển động đơn, chậm (hơi sương, ánh nắng dời, lá rung nhẹ, máy đẩy vào ≤ 5 %).
2. Thao tác tay (vặn, buộc, rót, cắm cành) **được** giao cho AI từ 30/11/2026 — nhưng mỗi clip **một** động tác chậm, tay bám vật, và phải qua QC tay 5 ngón ở 200 %; clip lỗi → render lại một lần, lỗi tiếp → ảnh AI tĩnh + chuyển động nhẹ. Rễ mọc / hoa nở / chó mèo cử động vẫn tránh (dễ méo).
3. Tay bám vật; ngón tay không chuyển động nhanh; không tay lơ lửng.
4. Mực nước, số chậu, số cành **khoá cố định** trong prompt và phải giống keyframe.
5. Gọi clip dài hơn cần 1–2 s, cắt 0,3–0,5 s đầu (handle).
6. Không lật ngang (flip) khung — đổi hướng tay/ánh sáng làm vỡ raccord.
7. Chỉnh màu về look mục 3.3 trước khi dựng; đưa qua QC mục 10 ở 200 % phóng to.

### 8.4 Thư viện khoá loài (thêm loài mới khi có video mới)
| Loài | Khoá hình dạng (đưa vào SUBJECT) | Negative riêng |
|---|---|---|
| Christmas cactus (*Schlumbergera*) | flat glossy jointed leaf-like segments linked end to end, **rounded scalloped edges** (true Christmas) or **pointed tooth-like edges** (Thanksgiving), tubular pink-magenta flowers at stem tips | no spines, no round leaves, no prickly cactus, no succulent rosette |
| Cà chua | compound serrated leaves, fuzzy stems, trusses of round fruit | no smooth glossy leaves, no fruit floating without stems |
| Tỏi | flat strap-like leaves, papery bulb with cloves | no onion-round bulb, no green onion tubes |
| Lô hội (aloe) | thick fleshy lance leaves with small soft teeth, rosette | no agave, no sharp black spines |
| Ớt | glossy oval leaves, white star flowers, hanging pods | no tomato leaves |
| Chanh Meyer lùn (chậu) | glossy oval pointed leaves growing singly on thin green-brown twigs, one slender woody trunk, small white five-petaled blossoms | no orange or lime fruit, no compound or serrated leaves, no ficus |

---

## 9. Phiếu shot & cách ghi vào `video-map.json`

Giữ schema hiện có (`a · sec · t · show · q · alt · p · text`). Thêm các trường **không bắt buộc với máy, bắt buộc với người**:

| Trường | Giá trị | Từ mục |
|---|---|---|
| `claim` | mã `C..` của câu (hoặc `-`) | 0 |
| `proof` | `1–5` vị trí trong chuỗi chứng minh | 6.1 |
| `set` | `SET_KITCHEN`… | 4 |
| `lens` | `24/35/50/85/100M` + khẩu | 2.2 |
| `angle` | `eye-seated / top / low` | 2.3 |
| `move` | `lock / push / slide / top / walk / rack` | 2.4 |
| `look` | `GD-Day-Natural / GD-Golden-Hour / GD-Holiday-Interior` | 3.3 |
| `who` | `T1/T2/T3 + @TAY_A/B` hoặc `none` | 5 |
| `fit` | điểm Stock Fit /10 (t=S) | 7.2 |
| `lock` | `REAL` (cấm AI) hoặc bỏ trống | 13.1 |
| `card` | `{"kind": notice/vs/table/timeline/two/pages/thermo/zones/y, …}` (t=G) | 12 |
| `amb` · `foley` | khoá tiếng nền · danh sách foley (tệp `_LIBRARY/sfx/amb_<k>.mp3`, `foley_<k>.mp3`) | 11 |

Ví dụ (video 103):
```json
{"a": "If more than the bottom's under water, just pour a little out.", "sec": "M3", "t": "S",
 "show": "cành Christmas cactus trong cốc thuỷ tinh, nước chỉ chạm đáy, tay đang rót bớt",
 "q": "cactus cutting glass water hands", "alt": "V12", "claim": "C14", "proof": 3,
 "set": "SET_KITCHEN", "lens": "50 f/4", "angle": "eye-seated", "move": "lock", "look": "GD-Holiday-Interior",
 "who": "T1 @TAY_A", "fit": null}
```

---

## 10. QC 8 điểm trước khi dựng (mỗi shot, phóng to 200 % + xem thu nhỏ 200 px)

1. **Đúng loài và đúng chi tiết** (mép lá, số đốt, mực nước) — sai = loại.
2. **Khớp lời** — hình làm đúng **động từ** và **số** của câu đọc; không thể hiện điều kịch bản không nói (vd không cắt cành khi đang nở, trừ shot ❌).
3. **Tay** — 5 ngón, bám vật, cùng tay áo trong phần.
4. **Bối cảnh Mỹ** — 0 vật trong danh sách cấm mục 4.
5. **Màu** — nằm trong bảng mục 3.1 sau chỉnh; xanh lá không neon; không bóp đen.
6. **Sạch** — 0 chữ, 0 logo, 0 watermark, 0 mặt; đáy 18 % thoáng cho phụ đề; góc dưới-phải chừa sticker equalizer.
7. **Không trùng** — clip ≤ 2 lần/video, không có trong 3 video gần nhất; ảnh AI chạy `kiem_keyframe_trung.py` (pHash) của kit Edo trước khi đưa sang video AI.
8. **Âm thanh** — mọi động tác tay có tiếng (foley), có tiếng nền đúng bối cảnh (mục 11).

---

## 11. Âm thanh phim tài liệu

- **Tiếng nền theo bối cảnh:** bếp (tiếng phòng yên, đồng hồ, lò sưởi rì rì mùa đông) · hiên (gió nhẹ, chim — đúng mùa và vùng: chim sẻ đông, ve mùa hè miền Nam) · vườn (gió, côn trùng nhẹ) · nhà kính (mưa gõ màng). Âm lượng thấp, nằm dưới giọng.
- **Foley bắt buộc** cho mọi động tác tay: rót nước, chậu đất nung chạm bàn, đất xới, giấy khăn, kéo đặt xuống.
- **Nhạc:** giữ template — chỉ 0:00–1:00, ~0,09, acoustic ấm. Nghỉ chương: 1 nốt guitar/piano ngắn thay cho nhạc chạy liên tục.
- **Nguồn nhạc (user chốt 30/11/2026):** Suno qua **key4u** (`suno_music_open`, ~$0,24/lần, ra 2 bản) bằng `tools/garden_bgm.py make <preset>` → `_LIBRARY/music/` + `manifest.json` (sổ nguồn). Preset: `warm-acoustic` (mặc định) · `holiday-acoustic` (mùa lễ) · `golden-field` (hè–thu ngoài trời) · `chapter-sting` (nốt chuyển chương). Kiểm không lọt giọng hát bằng earshot `describe` trước khi dùng; chọn bản dải tần đầy hơn. Tạo một lần, dùng lại theo mùa — không tạo mới mỗi video. Kiểm điều khoản thương mại của gói Suno/key4u.
- Không SFX hoạt hình, không «whoosh» trên shot thật (whoosh chỉ cho thẻ chữ như template).

---

## 12. Thẻ dữ liệu (Data Cards) — làm video sinh động mà không thêm hình thật

Thẻ dữ liệu là «diễn viên thứ hai» của kênh faceless: chúng gánh con số, so sánh, lịch, để shot thật chỉ phải gánh bằng chứng. Nâng từ luật «1-1-1» của V4.0, giữ phong cách bảng phấn đã duyệt (`tools/garden_gfx_chalk.py`, font Ink Free, khung đen, bảng xanh).

### 12.1 Loại thẻ (dùng đúng `card.kind` có sẵn trong `tools/garden_cards.py`)
| Vai trò | `card.kind` | Trường | Dùng khi câu đọc có | Ví dụ 103 | Giữ |
|---|---|---|---|---|---|
| Một con số / quy tắc | `notice` | title, big, small | số trung tâm, «rule», «no more than» | big `30 → 10` · small `one-third rule` | 4–7 s |
| So sánh ❌/✅ | `vs` | left, right, mid | đúng/sai, loại A/loại B | `TOO DEEP` vs `JUST THE BOTTOM` · mép răng vs mép tròn | 6–9 s |
| Bảng đối chiếu nguồn (Editorial Signature) | `table` | title, rows[[nhãn, nội dung]] | CITE_ZONE, nguồn lệch nhau | 4 dòng thời gian ra rễ | 9–15 s |
| Lịch / dòng thời gian | `timeline` | items[] (+ `at` hiện dần) | tháng, tuần, mùa | lịch 4 mốc · T4 → T10 ✖ nụ | 6–10 s |
| Hai con số / đếm | `two` | items[[nhãn, giá trị]] | hai mốc, «week three … week eight» | `WEEK 3` · `WEEK 8` | 3–6 s |
| Nguồn thật | `pages` | pages[[ảnh chụp trang, nguồn]] | lần đầu nhắc một nguồn | trang Penn State · trang ASPCA | 4 s, ≤ 1 lần/5 phút |
| Nhiệt độ / zone / sơ đồ chữ Y | `thermo` · `zones` · `y` | xem docstring `garden_cards.py` | nhiệt độ, USDA zone, cắt tỉa | (không dùng ở 103) | 5–8 s |
Thiếu loại thẻ mới → thêm hàm vào `garden_cards.py`, không vẽ tay.

### 12.2 Luật thẻ (khoá cứng)
1. **Số trên thẻ = số trong lời đọc** (`garden_map.py check` đã kiểm `text`). Thẻ mang số để lời đọc khỏi đọc lại chuỗi số (L18).
2. **1-1-1:** 1 ý · 1 số hoặc 1 cặp so sánh · ≤ 1 dòng phụ. Dòng chính ≤ 4 từ, cả thẻ ≤ 10 từ — đọc kịp trên TV từ sofa.
3. **Mật độ:** 1 thẻ mỗi 30–60 s phần thân; phút đầu 2–3 thẻ (`notice` + `timeline`…); **phút 4–6 bắt buộc ≥ 1 `table` hoặc `vs`** (đè vùng rơi L5 — `garden_map.py check` chặn). Hai thẻ cách nhau ≥ 7 s.
4. **Thẻ đặt lên hình thật khi được** (đồ hoạ nửa trong suốt góc trái trên shot macro); thẻ toàn khung chỉ cho `table` và `timeline`.
5. **Chuyển động thẻ:** chữ hiện theo nhịp lời (từng dòng), mũi tên/vòng phấn tự vẽ 0,4–0,6 s, mỗi hiệu ứng có SFX theo template. Không xoay, không nảy kiểu hoạt hình.
6. **Mỗi thẻ gắn 1 mã `C..`** trong `video-map.json` (`claim`); thẻ không mã chỉ được là `timeline`, `pages`, `zones` (máy chặn phần còn lại).
7. Không chữ hứa trên thẻ mà title không có (L17), không «easy/guaranteed».

### 12.3 Ghi vào `video-map.json`
Cảnh thẻ dùng `t: "G"` và `card: {"kind": ..., <trường của kind>}` + `claim`. `garden_cut.py render` dựng thẻ thành clip (hiện dần theo `at`, mỗi lần đổi hình có woosh).

---

## 13. Khoá cứng shot thật & tối ưu kho shot thật

Shot thật đúng nghĩa (đúng loài, đúng thao tác, kiểu Mỹ) **hiếm** — nên phải dành cho chỗ không gì thay được, và vắt kiệt từng clip.

### 13.1 Cảnh `lock: "REAL"` = **ưu tiên** hình thật (không còn cấm AI)
> **Sửa luật 30/11/2026 (user chốt):** stock thật chỉ **phụ hoạ**, không cần đúng loài; cảnh thiếu stock dùng **video AI** (Goha Pro) để làm nhanh. `lock: "REAL"` nay chỉ nghĩa là: nếu kho có clip thật **hợp** thì dùng trước; không có thì AI. `garden_map.py check` không còn chặn cảnh REAL dùng `t: "V"`.

Đánh `lock: "REAL"` cho cảnh thuộc một trong 7 nhóm:
1. **Shot bằng chứng** (bước 4 chuỗi 5 shot) của câu có mã `C..`.
2. **Nhận diện loài** (mép lá, hoa, đốt, rễ) — chỗ AI sai nhiều nhất.
3. **Thao tác tay tinh** (vặn, bẻ, cắt, buộc, cắm cành, rót).
4. **Nước & đất chuyển động** (rót, tưới, đất rơi).
5. **Kết quả thật** (rễ đã mọc, cây đã ra hoa, cây hồi phục).
6. **Động vật** (chó mèo cạnh cây).
7. **3 shot đầu của hook** (người xem quyết ở lại trong 3 giây đầu).

Không có clip thật hợp cho cảnh `REAL` → **video AI** (`t: "V"`, prompt theo 8.2 + khoá loài 8.4). Stock Fit hạ còn ≥ 6/10 và **bỏ** điều kiện «đúng loài» cho cảnh thật.

### 13.2 Phân bổ ngân sách shot thật (làm trước khi tìm stock)
- Đếm số cảnh `REAL` trong map → đó là **ngân sách cứng**. Tìm stock cho nhóm này **trước**, cảnh mềm (bối cảnh, không khí) sau.
- Cảnh mềm (bối cảnh, chuyển phần, không khí, tay không thao tác) **không** được lấy clip đang dự trữ cho cảnh `REAL` — dùng ảnh AI, đồ hoạ hoặc clip thứ cấp.
- Mỗi video báo 1 dòng: `REAL: cần N · có M · chuyển G: K`.

### 13.3 Vắt kiệt một clip thật (trong luật ≤ 2 lần/video)
1. **Tách cỡ cảnh từ nguồn 4K:** một clip 4K cho 2 lần dùng **khác cỡ** (toàn → cận 150 %), cách nhau ≥ 60 s, không trong cùng một phần. Đếm là 2 lần dùng.
2. **Tách đoạn:** clip dài ≥ 15 s → chọn 2 đoạn có **động tác khác nhau** (đặt cốc · rót nước).
3. **Đổi tốc độ:** nguồn 60 fps → 50 % cho shot bằng chứng giữ lâu (hero hold) mà không phải lặp.
4. **Đặt thẻ lên trên:** một shot thật + thẻ `vs`/`notice` khác nhau = hai nhịp thông tin khác nhau, người xem không thấy lặp.
5. **Cấm:** lật ngang (vỡ hướng tay & ánh sáng), quay ngược (nước chảy ngược lộ ngay), đổi màu để «giả clip mới».

### 13.4 Kho thật dùng lâu dài (`_LIBRARY`)
- Gắn nhãn mỗi clip trong `catalog.csv`: `species · action · set · look · proof_type · season · fps · res · fit`.
- Ưu tiên tải và lưu clip **đa dụng** (tay đặt chậu đất nung, rót nước vào cốc, bàn bếp có cửa sổ) — mỗi clip đa dụng cứu nhiều video.
- Xoay vòng giữa các video: không dùng lại trong 3 video gần nhất; sau đó được dùng lại tối đa 1 lần mỗi 5 video, **khác cỡ cảnh** lần trước.
- Một nhóm `REAL` thiếu stock lặp lại ≥ 3 video (vd tay vặn đốt Christmas cactus) → ghi vào `_LIBRARY/thieu-shot-that.md` để user cân nhắc mua/quay 1 lần, dùng lâu dài.

---

## 14. Giọng ElevenLabs & dựng tự động hoàn toàn

### 14.1 Giọng
- **ElevenLabs** — `voice_id` `Aa6nEBJJMKJwJkCx8VU2` (user đưa 30/11/2026) ở `channel.config.json` → `voice`; khoá `ELEVENLABS_API_KEY` chỉ nằm trong `.env`.
- Lệnh: `python -X utf8 tools/eleven_voice.py scripts/<video>/script.md` (ước tính, 0 credit) → thêm `--go` để thu thật. Cache từng đoạn trong `voice/chunks/` — chạy lại không trả tiền hai lần.
- Gọi bản **with-timestamps** (mốc từng ký tự/từ) → `voice.mp3` + `voice.srt` + `voice.words.json`. Không có mốc thật thì **không** chốt thời lượng shot (luật V4.0).
- Ngắt giữa phần bằng cú pháp ngắt của ElevenLabs (vd `<break time="0.7s"/>`); đo tốc độ thật sau lần đầu và ghi `wpm` vào `video-map.json` (đang mặc định 165).

### 14.2 Dựng tự động — người chỉ duyệt, không ghép tay
Dựng bằng **`tools/garden_cut.py`** (ffmpeg, không cần CapCut; builder CapCut cũ `garden_build_capcut.py` chỉ còn cho bài cũ):
1. `garden_map.py check` — kiểm luật bible (map có `"bible": "garden-doc-v1"` thì chặn).
2. `garden_cut.py plan <map> --ai-dir <thư mục clip AI>` — có `voice/voice.words.json` thì dùng **mốc thật từng từ**; chia shot theo hợp đồng nhịp; ghi `footage/shotlist.csv` + `scenes-timed.json` (kèm look, amb, foley).
3. `garden_cut.py render <map> --from 0 --to 60` — xem trước 1 phút; bỏ `--from/--to` để ra `build/final.mp4`. Tự làm: thẻ dữ liệu (`garden_cards.py`), **look màu** (`garden_look.py`), chữ Impact + woosh, **tiếng nền + foley**, giọng chuẩn −14 LUFS.
4. Nhạc nền 0–60 s: chọn bản trong `_LIBRARY/music/` (tạo bằng `garden_bgm.py` nếu thiếu) → `tools/garden_music.py mix build/final.mp4 <bản nhạc>`.
5. **QC chuyển động (BẮT BUỘC, thêm 02/12/2026 — lỗi giật ở video 105):** `python -X utf8 tools/garden_qc_motion.py build/final-music.mp4 --shotlist footage/shotlist.csv --clips <thư mục clip AI>` → phải **PASS** (khung trùng ≤ 3 %, fps bản dựng = fps clip gốc). Trượt = không đưa người duyệt.
   - **Luật fps:** clip Muse/Veo là **24 fps** → `garden_cut.py` xuất **24 fps** (`FPS = 24`). ⛔ Không dùng `fps=30` cho clip 24 fps: 4 khung gốc thành 5 khung bằng cách nhân đôi 1 khung → đứng hình mỗi khung thứ 4–5 (giật 6 Hz), đo được 18 % khung trùng, dx lặp «3 bước + 1 đứng».
   - **Ken Burns mặc định TẮT** (`KENBURNS = False`): zoom 6 % + lia xen kẽ trái/phải mỗi shot làm hình lắc lư và đảo chiều ở mỗi điểm cắt; clip AI đã có chuyển động riêng. Muốn bật, làm sub-pixel (supersample) và không đảo chiều giữa các shot cùng clip.
   - Nguồn khác fps (stock Pexels 25/30/60 fps) → chuyển về 24 bằng `fps=24` chỉ khi tỉ lệ chia hết gần đúng; nếu không, ưu tiên `framerate=fps=24` (pha trộn) cho shot đó.
6. Người duyệt: xem 1 lượt TV + 1 lượt điện thoại; sửa bằng cách **đổi `video-map.json` rồi plan/render lại**, không sửa tay.

⚠️ Còn thiếu: tệp tiếng nền `amb_*.mp3` và foley `foley_*.mp3` trong `_LIBRARY/sfx/` (hiện chỉ có woosh, swing — render báo «THIẾU» và bỏ qua). Sticker equalizer chỉ có ở đường CapCut cũ.
Kiểm màu: `garden_look.py measure <clip> --look <look>` (so đích mục 3.1) · `garden_look.py preview <clip> <look> <out.jpg>` (ảnh trước | sau).

---

## 15. Chuyển agent tự động để tiết kiệm token

Mỗi bước giao cho đúng hạng model (`channel.config.json` → `model_routing.steps`). Agent chỉ nhận **đường dẫn tệp + số mục bible cần đọc**, trả **JSON + tóm tắt ≤ 10 dòng**. Orchestrator không đọc lại tệp lớn, chỉ đọc kết quả.

| Bước | Ai làm | Đọc gì (chỉ phần này) | Trả gì |
|---|---|---|---|
| Thu giọng + mốc | **script, không LLM** | `script.md` | `voice.*` |
| Lập `video-map.json` (cảnh, `lock`, `card`, `claim`, ống kính, look) | **Sonnet** | `script.draft-markers.md` · bible mục 4–9, 12–13 · `retention-spine.md` | map + 1 dòng ngân sách REAL |
| Kiểm map | **script** (`garden_map.py check`) | map | PASS/FAIL |
| Tìm & tải stock | **Haiku** (chỉ chạy lệnh) | map | ảnh tổng hợp |
| Chọn stock (nhìn ảnh, chấm Fit) | **Sonnet** (thị giác) | ảnh tổng hợp + `show` | `picks.json` |
| Viết prompt AI | **Haiku** điền khung mục 8.2 | cảnh `V` + bible 5.2, 8 | `ai-clip-prompts.md` |
| Render AI | **user duyệt** → Goha Pro | — | ảnh/clip |
| QC 8 điểm | **Sonnet** (thị giác); Opus chỉ khi QC báo nghi vấn | ảnh tổng hợp từng phần | danh sách loại/sửa |
| Thẻ, shotlist, dựng | **script** (`garden_cut.py plan/render`) | map + voice | `build/final.mp4` |
| Duyệt cuối | **user** (+ Opus xem mẫu 10 khung nếu cần) | — | — |

Luật chung: không gửi cả bible cho agent nào; khâu hình không đọc transcript đối thủ hay research đầy đủ; lỗi lặp lại → sửa bible, không vá trong prompt từng lần.

---

## 16. Quy trình từ kịch bản đến draft (thứ tự cứng)

1. **Kịch bản đã duyệt GATE [3]** — không sửa lời.
2. **Thu giọng ElevenLabs** (mục 14.1) → SRT + mốc từng từ. Chưa có mốc thật thì chỉ lập nháp bản đồ hình, **không** chốt thời lượng shot (luật V4.0).
3. **Lập `video-map.json`** theo mục 9 (skill `garden-video-map`, agent Sonnet — mục 15) — mọi cảnh quay được gán `S` trước; đánh `lock: "REAL"` (mục 13.1) và `card` cho thẻ dữ liệu (mục 12). Báo ngân sách REAL.
4. **Chọn bộ khoá của video:** 1 `SET` chính + 2 phụ · 1 `@TAY` · 1 bảng màu mùa · 1–2 look · danh sách loài (mục 8.4). Ghi vào đầu `video-map.json` (`style`, `negative`).
5. **Tìm stock — cảnh `REAL` trước, cảnh mềm sau** (`footage_pick.py search`), chấm Stock Fit, chọn, vắt kiệt clip theo 13.3. Cảnh `REAL` không đạt 8/10 → **`G`** (không AI); cảnh mềm không đạt → `G` hoặc `V`.
6. **AI cho phần còn thiếu:** viết prompt theo 8.2, **làm 1 cảnh mẫu trước**, qua QC 8/8, rồi mới render lô (luật V4.0 «c01 trước»).
7. **QC 8 điểm** toàn bộ, sửa/loại.
8. **Dựng tự động** (mục 14.2): `garden_cut.py plan` → `render --from 0 --to 60` (xem trước) → `render` (bản đủ); thẻ dữ liệu, look mục 3.3, foley + tiếng nền mục 11 tự áp. Sửa bằng map rồi plan/render lại.
9. **Duyệt cuối:** xem cả video trên TV hoặc màn ≥ 40″ một lượt + điện thoại một lượt.

---

## 17. Áp cho big-idea-103 (Christmas cactus) — bộ khoá đề xuất

- **SET chính:** `SET_KITCHEN` (bậu cửa sổ bếp + bàn butcher-block) · phụ: `SET_PORCH` (chỉ toàn cảnh mở phần), `SET_SHED` (cảnh vào chậu M4).
- **Người:** `@TAY_A`, áo len đan màu kem, nhẫn trơn.
- **Bảng màu:** Đông / lễ · look `GD-Holiday-Interior` cho hook, M1, M5, kết; `GD-Day-Natural` cho M2–M4 (thao tác cần màu thật).
- **Loài:** Christmas cactus mép tròn làm cây mẹ (khớp tiêu đề) — shot so sánh M1 có thêm Thanksgiving cactus mép răng. ⚠️ **Chờ user chốt.**
- **Shot bằng chứng bắt buộc (bước 4):** C38 đếm ngọn (top-down) · C06 khớp đốt (macro) · C09–C12 vết cắt khô (macro) · C14 mực nước chạm đáy (macro, ngang mặt nước) · C21 rễ ~1 inch cạnh thước (macro) · C33 3 cành/chậu 4 inch (top-down) · C26 rễ qua lỗ thoát nước (macro, góc thấp).
- **Không AI:** vặn cành, rót nước, rễ trong nước, mép lá so sánh, chó mèo.

---

## 18. Còn mở — cần user quyết
1. ~~Mức lộ người~~ → ✅ **T1–T3** (user chốt 30/11/2026).
2. Tỷ lệ AI tổng ≤ 25 % như mục 7.1 — giữ hay tăng?
3. Cây mẹ của 103: Christmas cactus mép tròn hay Thanksgiving cactus?
4. ~~Thông số look~~ → đã có trong `tools/garden_look.py`; duyệt độ đậm màu bằng mắt ở bản xem trước 103.
6. ~~voice_id~~ → đã có (30/11).
7. ~~Tool~~ → đã nâng cấp 30/11: `garden_map.py` (lock/card/look, ngân sách REAL, mật độ thẻ), `eleven_voice.py`, `garden_look.py`, `garden_cut.py` (mốc thật, look, tiếng nền, foley).
8. Gom tiếng nền và foley vào `_LIBRARY/sfx/` (`amb_kitchen`, `amb_porch`, `amb_garden_winter`, `foley_pour`, `foley_pot`, `foley_soil`, `foley_paper`…) từ nguồn miễn phí có giấy phép — chưa có.
5. Sau 3 video: nâng file này thành luật ACTIVE hay hạ (đo retention 0–1′ & 4–6′, CTR, bình luận chê AI).
