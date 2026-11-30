# Sổ phản biện — big-idea-104-jade-plant-care · vòng 1

> 30/11/2026. Nhận lỗi có dẫn chứng (C.. / luật ACTIVE / gate.py); bác lỗi bị ledger chứng minh sai.

## Nguồn
| Người phản biện | Model | Thư mục cách ly | Kết luận | Hook /35 |
|---|---|---|---|---|
| R1 Agy (`--sandbox`, khác hãng) | mặc định Agy | phan-bien-v1/agy/ | ĐẠT CÓ SỬA (2 CHẶN · 5 NÊN SỬA + cảnh báo dựng) | 28 |
| R2 Opus ngữ cảnh mới + Risk Score | opus | phan-bien-v1/opus/ | ĐẠT CÓ SỬA (1 CHẶN · 12 NÊN SỬA) · **Risk 9/10 PUBLISH** (lên 10 nếu sửa 2 câu hedging — đã sửa D9, D10) | 30 |
| R3 Đóng gói (L25) | sonnet | phan-bien-v1/dong-goi.md | ĐẠT CÓ SỬA (2 CHẶN thumbnail · 6 NÊN SỬA) · khớp title↔60 s 8/10 · thumb A 3/10 · B 3/10 · C 6/10 | — |

Bản gốc: `phan-bien-v1/agy/agy-phan-bien.txt` · `phan-bien-v1/opus/opus-phan-bien.md` · `phan-bien-v1/dong-goi.md` · bản trước sửa: `phan-bien-v1/script-truoc-sua.md`

## 🔴 Chờ user ở GATE [3]
- **Title C trượt L17 (R2 + R3):** «Behind Dropping Leaves» phủ cả 3 lỗi, nhưng ledger chỉ nối rụng lá với tưới (C01 thừa · C02 khát · C10 «Leaf drop is a symptom of watering issues»). Tìm thêm 30/11 (WI, Clemson, Penn State, SD State, NC State, UConn): không nguồn nào nói thiếu sáng / kính lạnh gây rụng lá — thiếu sáng → vươn dài, lá nhạt; lạnh → dặn tránh gió lùa/kính. → User chọn title mới.
- **Thumbnail:** A `1 DRINK A MONTH` CHẶN (1 nguồn, trái «đất quyết») · B `2-INCH FINGER TEST` CHẶN (L21 «TEST») · R3 đề xuất P1 vàng `LEAVES FALLING OFF?` / trắng `3 DECEMBER FIXES` · P2 `SQUISHY OR WRINKLED?` / `DECEMBER LEAF CHECK` · P3 `MUSHY LEAVES?` / `WATER LESS IN DECEMBER` — chốt ở bước thumbnail sau khi title chốt.

## ✅ Đã nhận → danh sách quyết định
| # | Mức | Từ | Câu gốc | Quyết định | Căn cứ |
|---|---|---|---|---|---|
| D1 | CHẶN | R2 (+R3) | «The other two are not enough light and a cold window at night. Now here's the good part.» | «The other two won't always drop leaves, but they'll wear a jade down: a spot that's too dim, and a cold window at night.» (bỏ «Now here's the good part» để giữ nhịp) | C10 · C15 · C16 · C21 · L17 |
| D2 | NÊN SỬA | R2 | «…which mistake it is, right there in the leaves» | «…how you're watering it, right there in the leaves» (giữ cụm loop) | lỗi #3 không có dấu hiệu trên lá |
| D3 | CHẶN | R1 (+R2, R3) | «give it a good soak till water runs out the bottom, then let it drain» | «go ahead and water it, then leave it be till the soil dries out again» | C04 · C06 · C03 |
| D4 | NÊN SỬA | R1 | «the stem goes soft» / «goes soft at the base» | «the stem can rot» / «the stem can rot right along with them» | C01 «stem to rot» |
| D5 | NÊN SỬA | R2 | đoạn «little canteen» (cơ chế không mã) | thay bằng chiều ngược có nguồn: «Don't swing too far the other way… bone-dry way too long… drop leaves too, and even quit growing.» | C02 · C07 |
| D6 | NÊN SỬA | R1 + R2 | «as close to the light as you can get it. A north window won't cut it» | «near a south or west window for the best winter light. A north window usually won't give it enough.» | C13 · C14 · trái C21/C23 |
| D7 | CHẶN | R1 (+R2) | khối thú cưng @9:20, thiếu triệu chứng | dời lên M2 ngay sau chỗ cửa sổ («A sunny sill's easy for a cat to reach») + đủ triệu chứng hai trang ASPCA + «symptoms can vary» | C34 · C35 · CR5 |
| D8 | NÊN SỬA | R1 | «go back to watering like normal» | «go back to watering whenever the soil's dry» | C26 · C04 |
| D9 | NÊN SỬA | R2 (Risk #8) | «At night, it's the coldest spot in the room.» | «At night, that window can turn into one of the coldest spots in the room.» (+ đổi cụm LOOP header) | hedging |
| D10 | NÊN SỬA | R2 (Risk #8) | «are just what a jade needs to start setting buds» | «are part of what helps a jade set buds» | C24 · C30 |
| D11 | NÊN SỬA | R2 | thẻ «Look at the leaves… Touching the glass means too cold» | «Look at the plant… Leaves on the glass means move it back.» | C21 · C23 |
| D12 | NÊN SỬA | R2 (L11) | «Now, I'll be straight with you.» | «Now, fair warning.» | L11 |
| D13 | NÊN SỬA | R1 + R2 | «Here's another place the sources split.» | «Here's another spot where the advice splits.» | E7 giọng tài liệu |
| D14 | GỢI Ý nhận | R2 | «It can help it bloom.» | «It can even help a grown jade bloom now and then.» | C28 · C29 |

## ❌ Đã bác
| Lỗi | Từ | Lý do bác |
|---|---|---|
| L6: cần con số trước 0:20 | R1 | Title không phải claim sốc có số; C01 ở ~0:12 là bằng chứng nguồn; R2 chấm L6 ✓ |
| «don't always mean it's cold» hạ lời hứa | R3 | Sau D1, kính lạnh không còn bị gán là nguyên nhân rụng lá → câu này khớp ledger (không nguồn nối lạnh ↔ rụng lá) |

## Cảnh báo dựng (chuyển sang video-map)
Không dùng footage *Portulacaria afra* / Peperomia thay *Crassula ovata* · mép lá đỏ phải là viền đỏ nhẹ trên lá xanh khoẻ (C18), không phải cháy nắng · không quay thú cưng ngửi/gặm jade không có ❌ · không quay lá áp kính như cách đúng · hoa jade = minh hoạ (C28) · thẻ nguồn theo header script.

## Sau sửa
`gate.py` PASS (1.665 từ · 60 thẻ · 42/44 mã · 0 số ngoài danh sách) · lint PASS · loop A 74 s · B 164 s · C 82 s.
Đường nhanh: **KHÔNG đủ điều kiện** (YMYL độc thú cưng — research-brief mục YMYL) → chạy vòng 2.
