# Báo cáo lỗi model · Nhóm XYZ

Người tổng hợp: P3 (cập nhật từ `batch_report.json`, `flags.csv`, `batch_report_sau_sua.json`, `audit_log.csv` và `fix_log.csv`).

## 1. Tóm tắt

Trong 6 lô pre-label PointPillars (1.092 box, 36 frame), nhóm đã xác nhận bằng script và mở box trực quan trên CVAT **2 lô bị lỗi cả lô** rõ ràng và đã sửa xong: **`lo4`** bị co kích thước toàn bộ class Car (`L-SIZE`, 135 box, 0% trong Bảng 4.3; đã sửa bằng `--class Car --scale-l/w/h 1.17 --keep-base` → `rate_E3` giảm từ 28,8% xuống 1,2%, 61% trong bảng) và **`lo6`** bị dịch độ cao toàn lô (`L-Z`, 192 box, đáy Car cao hơn mặt đất +0,518 m, `rate_E2 = 70,3%`; đã sửa bằng `--dz -0.44` → `rate_E2` giảm còn 37,0%, đáy Car về +0,078 m). Hai lô **`lo3`** (cờ dấu hiệu `L-YAW` Cyclist 41% nhưng soi 3/3 box đều là `E4`/`E6` do cây và xe đạp không người) và **`lo5`** (`L-NONE`, chỉ có lỗi lẻ `E1`/`E6`) được kết luận không hỏng cả lô và giữ nguyên pre-label gốc. Hai lô **`lo1`** (nghi `L-XY` Cyclist) và **`lo2`** (`L-NONE`) đang hoàn tất đối chiếu Vòng 2/Vòng 3 và sẽ cập nhật bổ sung trước mốc `lock-d25`.

## 2. Lỗi theo class × khoảng cách × batch

Bảng dưới thống kê **số box bị cờ / tổng số box** trong bán kính ngang 50 m theo 3 khoảng cách từ ego (`< 15 m`, `15–30 m`, `30–50 m`). Đây là **cờ tự động từ script (`flags.csv`, gồm E2/E3/E6)** trên pre-label gốc; cột cuối phân biệt rõ với lỗi đã xác nhận bằng mắt trong `audit_log.csv`.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số & Ghi chú soi thực tế |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 | 22/55 | 24/57 | `flags.csv` (script); chưa soi Vòng 2 |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | `flags.csv` (script; cờ `L-XY` ở `batch_report.json`) |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | `flags.csv` (script; n = 9 nhỏ) |
| lo2 | Car | 1/17 | 3/17 | 4/27 | `flags.csv` (script; `L-NONE`) |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | `flags.csv` (script; `L-NONE`) |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | `flags.csv` (script; n = 13 nhỏ) |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | `flags.csv` (script; class hiếm, chỉ có ở `lo2`) |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | `flags.csv` (script; class hiếm, chỉ có ở `lo2`) |
| lo3 | Car | 4/31 | 6/43 | 23/64 | `flags.csv` (script; cờ E2/E6 tăng mạnh ở 30–50 m) |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | `flags.csv` + `audit_log.csv` (P3 soi 3 box: 2 `E4`, 1 `E6`; bác bỏ `L-YAW`) |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | `flags.csv` (script; n = 7 nhỏ) |
| lo4 | Car | 17/28 | 24/51 | 24/56 | `flags.csv` + `audit_log.csv` (P3 soi 4 box: 2 `E3` xác nhận `L-SIZE`, 1 `E6`, 1 `E4`; P2 mở `p26` `E4`; P4 xác minh Vòng 3 `pp_id=324, 156` đều `OK`, không lệch XY) |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | `flags.csv` (script; 97% trong Bảng 4.3, bình thường) |
| lo4 | Pedestrian | 0/0 | 2/2 | 2/3 | `flags.csv` (script; n = 5 nhỏ) |
| lo5 | Car | 8/29 | 17/36 | 16/58 | `flags.csv` + `audit_log.csv` (P4 soi 2 Car: 1 `E1` ở 3,3 m, 1 `OK` ở 7,2 m) |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | `flags.csv` + `audit_log.csv` (P4 soi 1 Cyclist: 1 `E6` box ma bụi cây ở 11,7 m) |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | `flags.csv` (script; n = 10 đứng vỉa hè cao hơn mặt đường) |
| lo6 | Car | 29/32 | 32/51 | 32/45 | `flags.csv` + `audit_log.csv` (P4 soi 3 Car: 3/3 `E2` lơ lửng; xác nhận `L-Z`) |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | `flags.csv` + `audit_log.csv` (P4 soi 1 Cyclist: `E1`/nghi `E6` lỗi lẻ; `L-Z` xác nhận chung toàn lô) |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | `flags.csv` (script; đáy − ground +0,873 m, n = 5) |

*Nhận xét theo khoảng cách:* Ở các lô sạch (`lo2`, `lo3`, `lo5`), tỉ lệ cờ `E2`/`E6` tăng rõ ở vùng xa `30–50 m` do mật độ điểm LiDAR thưa. Ngược lại, ở lô hỏng cả lô như `lo6` (`L-Z`) và `lo4` (`L-SIZE`), tỉ lệ bị cờ cao đồng đều ngay cả ở cự ly rất gần `< 15 m` (`lo6 Car`: 29/32 = 90,6%; `lo4 Car`: 17/28 = 60,7%).

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | `model` *(đang chờ xác nhận Vòng 2)* | `batch_report.json` báo `L-XY` trên Cyclist (`suggest_dxdy` sau khử thiên lệch cảm biến); Car cùng lô không cờ. Cần kết quả mở view Top để chốt. |
| lo2 | `model` (lỗi lẻ bình thường) | `batch_report.json` trả `L-NONE` sau khi khử thiên lệch cảm biến ở `batch_rule_xy`; chỉ có vài cờ lẻ theo khoảng cách xa. |
| lo3 | `model` (lỗi lẻ E4/E6 làm báo nhầm L-YAW) | `audit_log.csv` dòng 1–3 (P3): 3/3 Cyclist bị cờ `L-YAW` là xe đạp không người (`pp_id=802`), không phải Cyclist (`pp_id=957`) và cái cây (`pp_id=418`). Không phải lỗi cả lô. |
| lo4 | `quy trình` / `model` (sai hệ số scale đầu ra class Car) | `batch_report.json`: Car `3,54 × 1,49 × 1,27 m` (0% Bảng 4.3, `rate_E3 = 0,288`) trong khi Cyclist cùng lô 97% đạt chuẩn. P3 xác nhận 2 Car thật trên 2 frame (`s03f52/p15`, `s04f27/p10`) nhỏ đều ~15%; nhân 1,17 giữ đáy hết cờ `L-SIZE`. |
| lo5 | `model` (lỗi lẻ E1/E6) | `batch_report.json` `L-NONE`. P4 soi 3 box: `s01f40/p5` (`pp_id=333`) Car ngược đầu 180° (`E1`), `s05f19/p27` (`pp_id=852`) box ma trên bụi cây (`E6`), `s02f33/p11` (`pp_id=186`) `OK`. |
| lo6 | `cảm biến` / `quy trình` (lệch offset trục z khi xuất/hiệu chuẩn) | `batch_report.json`: mọi class cùng bay cao ~0,44–0,55 m (`Car +0,518 m`, `Cyclist +0,555 m`, `rate_E2 = 70,3%`). P4 xác nhận 3/3 Car trên 3 frame (`s01f56/p5`, `s04f47/p14`, `s03f57/p7`) lơ lửng; dịch `dz = -0,44 m` đưa đáy về khớp các lô khác. |

## 4. So với Day 24

Đối chiếu trực tiếp với **2 điểm yếu có số của nhóm ở Day 24** (từ nhật ký Day 24 và kết quả T1 `prelabel_report.md` trên frame `s03f23`):
1. **Lỗi độ cao đáy (`E2`) lặp lại nhưng khác bản chất:** Ở Day 24, K1 L1 có **10 lỗi `E2`** ở Vòng 1 do người gán canh đáy chưa đều trên từng box; trong T1 (`s03f23`), pre-label cũng bị `R_DAY` bắt `E2` ở `p2` (thấp hơn v1 `0,49 m`), `p3` (cao hơn `0,31 m`), `p5` (cao hơn `0,37 m`). Ở Day 25, ngoài sai số lẻ từng box, `lo6` xuất hiện lỗi **hệ thống cả lô (`L-Z`, 135/192 box bị `E2`)** dịch đồng loạt ~+0,44 m — điểm khác biệt là lỗi này sửa được bằng một phép dịch duy nhất (`--dz -0.44`), còn lỗi lệch lẻ do người/model ở Day 24 phải chỉnh từng box.
2. **Box ma (`E6`) là điểm yếu dai dẳng của cả người gán/pre-label:** Ở Day 24, K2 L4 ghi nhận **32 lỗi `E6`** ở Vòng 1; trong T1 (`s03f23`), pre-label PointPillars tạo tới **22 box thừa cần xóa** so với bản v1. Ở Day 25, đúng kiểu lỗi này tiếp tục lặp lại trên mọi lô (ví dụ `lo3` `pp_id=418` vẽ box Cyclist vào cái cây, `lo4` `pp_id=499` vẽ box Car vào dải phân cách, `lo5` `pp_id=852` vẽ box Cyclist vào bụi cây) và thậm chí kéo theo **cảnh báo nhầm `L-YAW`** ở `lo3`.
3. **Lỗi ngược hướng (`E1`) khó phát hiện chỉ bằng LiDAR:** Ở T1 (`s03f23`), script Day 24 bỏ sót `p4` bị ngược yaw ~180° dù tâm và kích thước đúng; sang Day 25, P4 cũng phát hiện lỗi y hệt ở `lo5` (`s01f40/p5`, `pp_id=333`, Car ở 3,3 m không bị script gắn cờ nhưng trên camera bị ngược đầu 180°).

## 5. Chưa xem

- **`lo1` và `lo2`:** chưa có dòng mở box trực quan trong `audit_log.csv` tại thời điểm lập bản nháp T5 (đang chờ P1/P2 cập nhật kết quả Vòng 2 và P3 xác minh Vòng 3 cho `lo1`).
- **Class ít mẫu (`Truck` = 11, `Bus` = 4 chỉ có ở `lo2`; `Pedestrian` ≤ 14 mỗi lô):** không đủ mẫu số tối thiểu (20 box) để chạy quy tắc lỗi cả lô và chưa mở soi riêng trong quỹ 40 lượt; chỉ theo dõi qua QC T6 và Bảng 4.3.
- **Cự ly > 50 m và các mã lỗi `E5` (thiếu box), `E8` (occluded):** nằm ngoài phạm vi quét 50 m hoặc ngoài khả năng đo tự động của `batch_checks.py`, chỉ được kiểm soát phần nào qua mẫu ngẫu nhiên và vòng QC 60 box ở T6.
