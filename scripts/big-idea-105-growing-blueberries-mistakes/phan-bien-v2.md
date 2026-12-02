# Sổ phản biện — vòng 2 · big-idea-105 · 02/12/2026

**Phạm vi:** chỉ `phan-bien-v2/vung-da-sua.md` (17 đoạn đã sửa sau vòng 1) + 1 câu trước/sau. Hook, title, chữ thumbnail **không đổi** nên không chấm lại Hook và không chạy lại R3.
**R2 Opus (ngữ cảnh mới):** ĐẠT CÓ SỬA · **Risk Score cả bài 9/10 → PUBLISH** (lên 10/10 khi nhận sửa Đoạn 7) · 0 CHẶN · 4 NÊN SỬA · 7 GỢI Ý.
**R1 Agy (vòng 2):** xem cuối sổ (đang chạy lúc ghi).

## Nhận / bác — R2

| # | Mức | Vấn đề | Quyết định | Căn cứ |
|---|---|---|---|---|
| E1 | NÊN SỬA | «it's no quick fix» sai nghĩa C10 («ineffective»); C10 vs C16 chưa ghi | **NHẬN** — «it does little to bring the pH down [C10]… a small fall dose is sometimes allowed, so ask your extension office, and test again after [C16]». Ghi cặp C10/C16 vào Sổ bất đồng | Ledger C10, C16 |
| E2 | NÊN SỬA | «…has a pair… That's all there is to it» — không nói hai cây phải khác giống; tuyệt đối | **NHẬN** — «two different kinds growing together… [C17, C18, C21, C22]»; xoá «That's all there is to it» | Ledger C17–C22 |
| E3 | NÊN SỬA | «So a pair has to match… free» — «match» dễ hiểu là cùng giống; câu «free» không mã | **NHẬN** — «pick two kinds that can pollinate each other. Your state extension office can tell you which ones work where you live. [C23]» | Ledger C23 |
| E4 | NÊN SỬA | «no heavy lifting… light bags of bark» — lời hứa sức nặng không mã | **NHẬN** — xoá câu | Zero hallucination |
| E5 | GỢI Ý | «It won't take long» vênh «heavy job» | **NHẬN** — đổi «It's a small job, and it's worth the time» | — |
| E6 | GỢI Ý | «The bush tells you which one» không đúng với lỗi #2 | **NHẬN** — «Your bush will tell you which one, if you know where to look» | — |
| E7 | GỢI Ý | «folks» lặp 4 lần trong 3,5 phút đầu | **NHẬN một phần** — bỏ 1 lần ở M2 | E7 dân dã |
| E8 | GỢI Ý | Đoạn 10: C25 là bụi không tỉa nói chung, gán cho 1 cành già | **GHI** — câu «an old cane gives small fruit» giữ nhưng nguồn gốc hạng A ghi thẳng trong ledger; không đổi | Ledger C25/C31 |
| E9 | GỢI Ý | «plant when the ground's workable» không mã; lấy mẫu đất tháng 12 gặp đất đóng băng | **GHI** — lấy mẫu là việc của lab/người dùng; câu trồng là điều kiện thông thường, không nêu số liệu | — |
| E10 | GỢI Ý | Đoạn 13: «dry out fast» vs «7–10 ngày mới tưới» | **GHI** — đã tách: 1 inch/tuần là chuẩn (C45/46), 7–10 ngày chỉ khi khô hạn (C60); không đổi chữ | Ledger C45, C46, C60 |
| E11 | GỢI Ý | Đoạn 16: phần gọi lại 3 câu (L16 muốn 1 câu) | **GHI** — lint L16/L23 PASS (kết ≤12 s); giữ 3 ý ngắn | gate.py |

**Sau khi áp E1–E7:** `gate.py --nhan sau-phan-bien-v2` **PASS** (1.664 từ ≈ 10,1′; 0 lỗi; số liệu 0 ngoài danh sách; mã claim 55/61).

## R1 Agy vòng 2 (thật, `--sandbox`) — ĐẠT CÓ SỬA · Risk Score 15/100 (thấp)
Trùng R2 ở 4 lỗi NÊN SỬA (E1–E4) → đã nhận cả bốn. Thêm:
- **NHẬN** «which one» → «which of the four it's got» (đồng thuận với E6).
- **GHI** C37 «or the whole crop if you cut it all the way back»: suy ra từ «up to all canes» chứ ledger không nói mất cả vụ → **BÁC**, giữ «give up some berries that first summer».
- **GHI** lấy mẫu đất tháng 12 ở bang lạnh có thể đóng băng → ghi cho SEO/pinned: «ask your lab about winter sampling»; không vào lời đọc.
- Cảnh báo dựng: chữ lớn `PLAN NOW — PRUNE LATE WINTER (JAN–MAR)` ở cảnh tỉa; thẻ nguồn đủ OSU/Penn State/UMaine/UVM/UConn/Rutgers/UMD/UF-IFAS/UNH/Illinois/Iowa State + Poison Control `1-800-222-1222`; không quay thú cưng/trẻ nhỏ cạnh bao phân; phủ gốc không chất sát thân; vòng phân 12–18 in.
**Cuối:** `gate.py` 7/7 PASS · script 1.664 từ ≈ 10,1′.
