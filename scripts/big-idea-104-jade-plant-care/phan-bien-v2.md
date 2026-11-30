# Sổ phản biện — big-idea-104-jade-plant-care · vòng 2

> 30/11/2026. Soi `vung-da-sua.md` (6 vùng) + R2 chấm lại Risk Score cả bài.

| Người phản biện | Thư mục | Kết luận | Hook /35 |
|---|---|---|---|
| R1 Agy (`--sandbox`, khác hãng) | phan-bien-v2/r1/ | ĐẠT CÓ SỬA · 1 CHẶN (L6 0–20 s, lỗi #3 ở 0:26) · 2 NÊN SỬA | 29 |
| R2 Opus ngữ cảnh mới | phan-bien-v2/r2/ | ĐẠT CÓ SỬA · 0 CHẶN · 2 NÊN SỬA · **Risk 10/10 PUBLISH** | 30 |

## ✅ Nhận → quyết định
| # | Mức | Từ | Câu gốc | Quyết định | Căn cứ |
|---|---|---|---|---|---|
| E1 | CHẶN (R1) + NÊN SỬA (R2) | cả hai, đề xuất ngược nhau | «Sometimes it's being loved a little too much. Too much water… The other two won't always drop leaves, but they'll wear a jade down…» | Gộp: «A resting jade barely drinks in winter, so too much water can rot the stem and make the leaves let go. That's mistake number one of three. The other two wear a jade down in other ways: a spot that's too dim, and a cold window at night.» — cơ chế C03 ở 0:15 (L6) · bỏ «won't always drop leaves» (R2: hàm ý có khi gây rụng — không nguồn) · không nhận lỗi #2/#3 gây rụng lá (R1 vòng 1/R2) · lint `--hook` PASS | C01 · C03 · C15 · C16 · C21 · L6 · L17 |
| E2 | NÊN SỬA | cả hai | «and even quit growing» | «and stay stunted» | C02 «dwarfing» |
| E3 | NÊN SỬA | R1 + R2 (dựng) | GFX M4 `TOUCHING GLASS → TOO COLD` | `LEAVES ON GLASS → MOVE IT BACK` | C21 · C23 |
| E4 | GỢI Ý nhận | R1 | «Here's the first half of it.» (nghe như 2 điều kiện ban đêm) | «Here's part of the answer.» + đổi cụm LOOP header | loop C |
| E5 | GỢI Ý nhận | R2 (Risk #8) | «A short way does it.» | «A short way usually does it.» | hedging |

## ❌ Bác / để lại
- R1 After phần mở (gạch ngang «—a dim spot and cold night glass—») — gạch ngang dễ làm TTS đọc vấp; giữ ý, dùng câu E1.
- Gợi ý lặp «bone-dry» / «spot» (R2) — để TTS, không sửa (không sai dữ kiện).

## Sau sửa
`gate.py` PASS (1.661 từ ≈ 10:04 · 60 thẻ · 42/44 mã · 0 số ngoài danh sách) · lint cả bài PASS · lint `--hook` PASS (bước đầu 0:38) · loop A 73 s · B 164 s · C 82 s/75 s · cơ chế 0:15 · đủ 3 lỗi 0:25.
Orchestrator đối chiếu E1–E5 với Claim Ledger: khớp C01, C02, C03, C15, C16, C21, C23 — không dữ kiện mới.
**3R kết thúc sau 2 vòng:** 0 CHẶN còn mở · Risk Score 10/10 (R2) · Hook 29–30/35.
