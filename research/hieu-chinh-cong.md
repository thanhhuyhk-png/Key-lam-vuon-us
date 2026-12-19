# Hiệu chỉnh cổng chọn đề tài — 2026-12-16

Nguồn: `tools/du_bao.py cong` · số liệu YouTube Analytics lúc 2026-12-16T08:57:13.
Mốc: trung vị views_5d 10 video gần nhất = **383** → ngưỡng thắng 1,5× = **574**.

## Topic Gate (pipeline-state.md) ↔ kết quả thật

| Thư mục | Tín hiệu | Phán quyết | views_5d | So ngưỡng | Video |
|---|---|---|---|---|---|
| big-idea-058-garlic-in-pot | 3/3 | ƯU TIÊN | — | — | (chưa đăng / chưa ghép) |
| big-idea-059-ginger-store-bought | 3/3 | ƯU TIÊN | — | — | (chưa đăng / chưa ghép) |
| big-idea-060-pineapple-top | 3/3 | ƯU TIÊN | — | — | (chưa đăng / chưa ghép) |
| big-idea-061-potted-lemon-bloom | 2/3 | GO | — | — | (chưa đăng / chưa ghép) |
| big-idea-062-sunny-window-winter-veggies | 2/3 | GO-TEST | — | — | (chưa đăng / chưa ghép) |
| big-idea-093-pepper-overwinter | 3/3 | ƯU TIÊN | 289 | 🔴 dưới trung vị | Don’t Pull Your Pepper Plants Yet. They Can Live for Years |
| big-idea-095-root-cellar-humidity-zones | 3/3 | ƯU TIÊN | — | — | (chưa đăng / chưa ghép) |
| big-idea-096-winter-no-greenhouse | 2/3 | ƯU TIÊN CÓ ĐIỀU KIỆN | 169 | 🔴 dưới trung vị | No Greenhouse Needed 5 Ways to Grow Food All Winter |
| big-idea-097-hardwood-cuttings-fruit-bushes | 2/3 | GO-TEST | 440 | 🟡 ≥ trung vị | Stop Buying Fruit Bushes: Grow 6 for Free From Winter Cuttin |
| big-idea-098-amish-no-till-fall | 2/3 | GO-TEST | 570 | 🟡 ≥ trung vị | 4 Amish Fall Garden Habits That Beat a Rototiller |
| big-idea-099-what-to-plant-november-freeze | 2/3 | GO có điều kiện | — | — | (chưa đăng / chưa ghép) |
| big-idea-100-aloe-sequel | 2/3 | GO có điều kiện | — | — | (chưa đăng / chưa ghép) |
| big-idea-103-christmas-cactus-propagation | 3/3 | ƯU TIÊN | 405 | 🟡 ≥ trung vị | Christmas Cactus in Water: 10 Free Plants by Next Christmas |
| big-idea-106-lemon-tree-winter-care | 2/3 | GO | — | — | (chưa đăng / chưa ghép) |
| big-idea-107-low-light-plants-in-water | 3/3 | GO | — | — | (chưa đăng / chưa ghép) |
| big-idea-109-avocado-seed-after-sprouting | 2/3 | GO | — | — | (chưa đăng / chưa ghép) |
| remake-003-honeyberry-vs-raspberries | 2/3 | GO-TEST + CÚ ĐÁNH LỚN | — | — | (chưa đăng / chưa ghép) |

### Gộp theo số tín hiệu

| Tín hiệu | n có kết quả | Thắng | Trung vị views_5d |
|---|---|---|---|
| 3/3 | 2 | 0 | 347 |
| 2/3 | 3 | 0 | 440 |

## Danh mục 3 an toàn : 1 cú đánh lớn — 8 video gần nhất (bứt ≥ 5× = 1915)

| Ngày | Hạng | views_5d | Mức | Tiêu đề |
|---|---|---|---|---|
| 2026-12-14 | an toàn | — | — | Jade Plant Dropping Leaves? 3 Winter Care Mistakes to Fix |
| 2026-12-11 | an toàn | — | — | Growing Blueberries: 4 Mistakes Behind Few, Small Berries |
| 2026-12-01 | an toàn | 405 | 🔴 dưới | Christmas Cactus in Water: 10 Free Plants by Next Christmas |
| 2026-11-27 | an toàn | 570 | 🔴 dưới | 4 Amish Fall Garden Habits That Beat a Rototiller |
| 2026-11-26 | an toàn | 440 | 🔴 dưới | Stop Buying Fruit Bushes: Grow 6 for Free From Winter Cuttin |
| 2026-11-25 | an toàn | 169 | 🔴 dưới | No Greenhouse Needed 5 Ways to Grow Food All Winter |
| 2026-11-11 | CÚ ĐÁNH LỚN | 850 | ✅ an toàn | You’re Throwing Away Free Plants: Root These 9 in a Glass of |
| 2026-11-06 | an toàn | 289 | 🔴 dưới | Don’t Pull Your Pepper Plants Yet. They Can Live for Years |

Cú đánh lớn trong 8 video: **1** (mục tiêu 2). Ghi `HẠNG: CÚ ĐÁNH LỚN` trong pipeline-state.md khi chọn đề tài.

## Sổ dự báo san-y-tuong (research/du-bao.csv)

Dòng cột `hang` = `cu-danh-lon` thì `nguong_thang_view` là ngưỡng BỨT (P(thắng) = P(≥ 5× trung vị)).

| Ý tưởng | Verdict | P(thắng) | P25–P75 | views_5d | Kết quả |
|---|---|---|---|---|---|
| Winter sowing bang binh sua (6-7 hat chiu lanh) | GO co dieu kien | 0.60 | 649–1612 | — | chờ |
| Giam canh phong lu (geranium cuttings) -> cay mien phi  | GO co dieu kien | 0.64 | 873–9571 | 649 | 🔴 |
| Rose cuttings in a potato? One small study found no roo | GO co dieu kien | 0.43 | 622–2863 | 316 | 🔴 |
| Giu cay ot qua dong trong nha (phan 2 Infinite Bell Pep | GO co dieu kien | 0.56 | 762–1122 | 289 | 🔴 |
| Hoa hong trong chau qua dong (goi y YouTube; goc re che | GO co dieu kien | 0.56 | 685–3791 | — | chờ |
| Dont Buy a Greenhouse: 5 Free Ways to Grow Food Through | GO co dieu kien | 0.30 | 400–950 | 169 | 🔴 |
| Stop Buying Fruit Bushes: Grow 6 for Free From Winter C | GO-TEST | 0.30 | 350–1300 | 440 | 🔴 |

Sổ có **5** dòng có kết quả.

## Brier

```
Số video đã có kết quả: 5
Brier score: 0.218  (0 = hoàn hảo; 0,25 = ngang đoán bừa 50/50)
P(thắng) trung bình dự báo: 0.45 · tỷ lệ thắng thực: 0.00
Cổng ở mức biên trong các video thua: C5 chua dem×2, C1 bien (mau 9)×1, C2 vang (trung goc + bao hoa)×1, C2 noi bo bien×1, C7 vang (keyword)×1, C1 khung do (0 video hoai nghi OM>=2)×1, C1 chu de xanh (mau 42×1, 11 OM uoc tinh)×1, C2 vang (7 kenh meo)×1, C7 vang (rose cuttings 3.3K/th×1, keyword chinh <750)×1, C4 bien (nguon trung tam yeu)×1, C5 bien (0 clip rose/potato)×1, C1 bien (mau 7×1, lap lai trong mau 1 kenh)×1, C2 bao hoa khung vang (4 kenh/90 ngay)×1, C4 bien (1 trang mo)×1, C5 bien (43%)×1, C1 mau mong (9 video, p_thang may 0,50 da giam theo so do du bao)×1, C7 chua do VPH video moi×1, C4 chua mo nguon extension (bang chiu lanh)×1, C1 chua lay mau THR (uoc tay da giam)×1, C2 noi bo bien (053/091/092/094 giam canh, dang >=06/01/2027)×1, C7 chua do×1, C4 chua mo nguon extension×1, Topic Gate 2/3 (1 va 2 dat, 3 khong: keyword hardwood/fig/grape cuttings <750)×1
```

> Cách đọc: cỡ mẫu nhỏ thì chỉ xem hướng, không đổi ngưỡng. Đề xuất đổi ngưỡng Topic Gate / san-y-tuong
> chỉ khi ≥ 8 video có kết quả, và chờ user duyệt (topic-gate-en.md mục HIỆU CHỈNH).
