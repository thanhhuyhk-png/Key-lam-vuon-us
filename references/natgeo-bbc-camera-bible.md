# NatGeo & BBC Botanical Cinematography Bible (Garden US Standard)

> Chuẩn hóa ngôn ngữ **máy quay, ống kính, ánh sáng và chuyển động máy** theo tiêu chuẩn thực tế của các tổ quay phim thiên nhiên hàng đầu (**National Geographic**, **BBC *The Green Planet* / *Gardeners' World***, **Apple TV+ *Tiny World***, **PBS**).
> Áp dụng đồng nhất cho: **Prompt Muse AI / Veo**, **tuyển chọn Stock**, và **màu phim trong `tools/garden_look.py`**.

---

## 1. Bảng Máy Quay & Ống Kính Thực Chiến Theo 6 Cỡ Cảnh

| Cỡ cảnh (Shot Scale) | Chuẩn Máy Quay & Ống Kính (Real Cinema Rig) | Tác dụng thị giác (Vì sao đài lớn dùng) | Đuôi Prompt Chuẩn cho Muse / Veo (en-US) |
|---|---|---|---|
| **1. Wide Establishing** *(Bếp sáng / Bàn trồng cây / Góc vườn)* | **ARRI ALEXA 35 + Cooke S7/i 35mm T2.0** | Dải chuyển sáng (highlight roll-off) mịn, màu xanh diệp lục hữu cơ không bao giờ gắt neon, tông gỗ/đất ấm tự nhiên. | `shot on ARRI ALEXA 35, 35mm Cooke cinema lens, soft diffused morning window daylight 5400K, natural organic foliage greens, subtle film grain, locked tripod subtle micro-drift, 24fps documentary` |
| **2. Medium Hands Action** *(Đôi tay trộn đất, cắt tỉa, thay chậu)* | **ARRI ALEXA Mini LF + Zeiss Supreme Prime 50mm T2.2** | Màu da tay trung thực, độ sâu trường ảnh vừa đủ để người xem thấy rõ thao tác tay mà hậu cảnh vẫn mềm sang trọng. | `shot on ARRI ALEXA Mini LF, 50mm Zeiss prime lens at T2.8, hands-only medium shot, no faces, natural overcast patio daylight, crisp tactile soil and terracotta texture, authentic documentary cinematography, 24fps` |
| **3. 100mm Botanical Macro** *(Gân lá, lớp muối trắng, rễ thối vs rễ khỏe)* | **RED V-RAPTOR 8K VV + Canon 100mm f/2.8L Macro** | Độ phân giải vi chi tiết cực cao (lông tơ thân cây, tế bào lá mọng, hạt perlite), bokeh nền mượt mà không giả. | `shot on RED V-RAPTOR 8K, 100mm macro cinema lens at f/4, razor-sharp botanical micro-texture, natural backlit leaf translucency, velvety shallow depth of field, slow motorized slider push-in, BBC Green Planet documentary look, 24fps` |
| **4. Ground-Level Probe** *(Chui sát mặt đất, rễ non, mầm nhú, miệng chậu)* | **RED V-RAPTOR 8K + Laowa 24mm f/14 2× Probe Lens** | Vũ khí đặc trưng của *The Green Planet* & *Tiny World*: góc rộng dí sát 2cm vào vật thể tạo cảm giác chìm vào thế giới vi mô của cây. | `shot on RED V-RAPTOR with 24mm wide macro probe lens at soil level, immersive ground-level botanical perspective, crisp soil granules and glistening moisture, gentle forward glide, National Geographic natural history style, 24fps` |
| **5. High-Speed Tactile Slow-Mo** *(Xả nước đáy chậu, đổ đá pumice, giọt nước)* | **Phantom Flex4K (120fps conformed to 24fps)** | Từng giọt nước và hạt khoáng rời sắc nét, tạo độ thỏa mãn thị giác (ASMR visual) giữ chân cực mạnh trên Mobile. | `shot on Phantom Flex4K slow-motion at 120fps played back smoothly at 24fps, backlit water droplets draining cleanly from terracotta pot hole, crisp suspended soil and pumice particles, natural sunlight rim light, National Geographic cinematography` |
| **6. Overhead Flat-Lay** *(So sánh 2 mẫu đất, bày công thức 50/30/20, dụng cụ)* | **Sony VENICE 2 + 50mm Cinema Prime (Top-Down Rig)** | Hình học phẳng, sạch, không méo góc; lý tưởng để đặt cạnh hoặc ghép trực tiếp vào thẻ `GardenSplitWipe` / `GardenGaugeCard`. | `overhead flat-lay shot on Sony VENICE 2, 50mm prime lens, even soft north-window daylight on weathered cedar potting bench, authentic garden tools and soil mix neatly arranged, clean documentary framing, 24fps` |

---

## 2. 5 Quy Luật Quang Học Bắt Buộc Để Không Bao Giờ Có "Mùi AI Nhựa"

1. **Cấm từ khóa CGI / Plastic:** Tuyệt đối **KHÔNG** viết `8k octane render`, `unreal engine`, `hyperrealistic`, `vivid vibrant colors`, `cinematic teal and orange`, `glowing magical`. Thay bằng `organic natural history cinematography`, `ungraded neutral daylight`, `subtle 35mm fine grain`.
2. **Ánh sáng có nguồn thật (Motivated Natural Light):** Luôn chỉ rõ hướng sáng vật lý (`soft north-facing window light from camera left`, `dappled afternoon sun through garden trees`, `overcast outdoor garden light`). Không dùng đèn studio gắt.
3. **180° Shutter & Chuyển động máy có kiểm soát:** Chỉ dùng `tripod locked`, `slow motorized slider`, hoặc `gentle macro focus pull`. Cấm `handheld shaky vlog`, cấm `fast drone orbit`, cấm `whip pan`.
4. **Rào màu xanh lá (Natural Green Roll-Off):** Trong tự nhiên lá cây chứa sắc ô-liu và vàng đất, không bao giờ xanh lè bão hòa. Kết hợp prompt `muted natural olive-emerald foliage` với bộ lọc `huesaturation=saturation=-0.12:colors=y+g` trong `tools/garden_look.py`.
5. **Khớp ánh sáng giữa Video thật và Thẻ đồ họa Remotion:**
   - Cảnh `GD-Day-Natural` → Thẻ toàn màn hình dùng skin **`parchment`** (giấy thực vật kem ấm) + thẻ nổi Alpha dùng **`greenhouse`** (kính mờ xanh rừng sâu).
   - Cảnh `GD-Golden-Hour` / Mùa đông → Thẻ dùng skin **`harvest`**.
   - Cảnh trong nhà / Cửa sổ / Chẩn đoán rễ → Thẻ dùng skin **`greenhouse`**.
