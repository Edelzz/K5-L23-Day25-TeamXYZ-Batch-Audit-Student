
# Báo cáo nhóm · Day 25 · XYZ

Lớp L2-L3 · [Phân công P1–P4](../../TEAM.md) · Bản cập nhật đến phần đo của T4.

## T1 · Công sửa pre-label

Trên frame Day 24 `s03f23`, công sửa để khớp v1 giảm từ **9,6** với pre-label gốc xuống **6,0** với bản lưu job 48, tức **37,5%**. Phép đối chiếu dùng toàn frame vì bản lưu có thay đổi ngoài dải `pp_id` 0–9. [Báo cáo T1](../../ket-qua/prelabel_report.md)

## T3 · Đối chiếu số liệu sáu lô

Các cờ dưới đây được tái lập khi chạy lại commit `fd6f277` trên máy chung. Đây là kết quả đo trước khi soi CVAT và chốt QC. [Báo cáo batch](../../ket-qua/batch_report.json) · [Cờ từng box](../../ket-qua/flags.csv) · [Ghi chú P2](../../ket-qua/script_note.md)

| Lô | Cờ script | Bằng chứng so với lô cùng model | Sửa giữ lại / QC / quyết định |
| --- | --- | --- | --- |
| `lo1` | `L-XY` Cyclist | Tâm box trừ tâm điểm sau hiệu chỉnh thiên lệch là `(0,172; −0,229)` m, so với `(0,012; −0,012)` m, `n=58`; độ lớn chênh khoảng `0,270` m. | Chờ soi view Top và kiểm hướng lệch. |
| `lo2` | Không cờ lô | Car có vector `(0,160; 0,001)` m, so với `(0,025; 0,049)` m, chênh khoảng `0,143` m. Tỷ lệ Cyclist hợp Bảng 4.3 là 53% so với 97%, các chiều lệch khác hướng. | Chờ mẫu đối chứng. Tách trường hợp Truck nghi E6 khỏi quyết định cấp lô. |
| `lo3` | Tín hiệu `L-YAW` Cyclist | 41% trên 17 cặp, so với mốc 20%. | Chờ kiểm đầu–đuôi bằng camera. |
| `lo4` | `L-SIZE` Car | Trung vị `3,540 × 1,486 × 1,274` m. 0% hợp Bảng 4.3 trên 135 Car, so với 57%. | Chờ soi và xác minh tham số sửa. |
| `lo5` | Không cờ lô | Trung vị đáy Car cao hơn mặt đất `0,143` m, dưới ngưỡng `0,20` m. Pedestrian có 10 mẫu ground, chưa đạt điều kiện kết luận theo script. | P1 xác minh ở Vòng 3 nếu nhận được bản sửa. |
| `lo6` | `L-Z` Car và Cyclist, tín hiệu `L-YAW` Cyclist | Đáy cao hơn mặt đất `0,518/0,555` m, so với `0,079/0,116` m (`n=117/56`). Yaw 37% trên 27 cặp, so với 20%. | Có bản thử `dz = −0,44 m` cục bộ, chờ soi và kiểm chéo. |

### Khác biệt giữa bảng ngưỡng T2 và script P2

- **L-Z:** script dùng mốc vật lý `0,20 m` cùng chênh lệch `>0,15 m` giữa các lô và điều kiện đủ mẫu. Độ lệch so với đáy tham chiếu chỉ dùng làm chứng cứ. Cờ `lo6` vượt cả hai ngưỡng.
- **L-SIZE:** script yêu cầu ít nhất hai chiều lệch trên 8%, cả ba chiều lệch đều cùng hướng và tỷ lệ hợp bảng hụt hơn 25 điểm phần trăm. Vì vậy `lo4` có cờ và `lo2` cần soi đối chứng dù Cyclist xuống dưới 60%.
- **L-XY:** script dùng chuẩn vector chênh so với lô khác sau khi hiệu chỉnh thiên lệch LiDAR, xét cả Cyclist. Bảng T2 nêu ngưỡng theo từng trục trên Car. Cờ Cyclist `lo1` cần xác minh trực quan.
- **L-YAW:** hai cờ Cyclist qua ngưỡng `>30%` và `>1,5×` mốc đối chiếu. Quy tắc Car cùng làn trong dự kiến T2 chưa có trong script.

## T4 · Bàn giao của P1

P4 báo `lo6` nằm trên máy P4 tại **task 36 / job 37** (`D25-TEAMXYZ-lo6`, 6 frame, 192 cuboid). P4 đã nhận `lo5` tại **task 60 / job 64** và dự kiến soi `s01f40/p5` (`pp_id=333`), `s02f33/p11` (`186`) và `s05f19/p27` (`852`). Các ID task/job `lo1`–`lo4` chưa có trong hồ sơ trên máy P1. Task 44 / job 48 là bộ T1 riêng.

Vòng 1 bàn giao `lo1` cho P2 kiểm hướng lệch Cyclist và `lo2` cho P2 kiểm đối chứng trước khi cân nhắc phép sửa. Ở Vòng 2, P4 mở giúp P1 bốn box trên job 37. Nhật ký dùng `reviewer=P4` cho người mở thực tế và ghi P1 là người phụ trách lô. [Nhật ký audit](../../ket-qua/audit_log.csv)

| Thứ tự | Frame / box | `pp_id` | Quan sát P4 |
| --- | --- | ---: | --- |
| 1 | `s01f56/p5` | 580 | Car lơ lửng ở view bên và trước. Đáy tuyệt đối `5,267 m`, cao hơn ground ước lượng `0,408 m`. |
| 2 | `s04f47/p14` | 818 | Car bay cao hơn mặt đường, đáy tuyệt đối `1,223 m`, cao hơn ground ước lượng `0,679 m`. |
| 3 | `s03f57/p7` | 784 | Car bay cao. View bên thấy vạch điểm mặt đất nằm dưới đáy box. |
| 4 | `s05f41/p22` | 776 | Cyclist lệch `154,5°` so với Car gần nhất. Camera cho thấy xe xung quanh cùng chiều; điểm thưa nên vẫn cần phân biệt E1 với E6. |

Ba Car trên ba frame cùng lơ lửng, củng cố `L-Z` khi đối chiếu trung vị Car và Cyclist. Cờ yaw mới có một mẫu camera. `s02f34/p8` (`pp_id=234`) là mẫu yaw thứ hai có thể soi nếu P3 điều phối lượt dự phòng. Chưa có cơ sở xoay Cyclist cả lô.

Bản thử `lo6` với `dz = −0,44 m` giữ đủ 192 box. Trung vị đáy trừ mặt đất giảm từ `0,518` xuống `0,078 m` cho Car và từ `0,555` xuống `0,115 m` cho Cyclist, sát mốc `0,079/0,116 m` của các lô đối chiếu. Cờ E2 giảm **135 → 71**. Cờ lô `L-Z` biến mất trong lần đo lại; tín hiệu yaw vẫn còn. P2 kiểm ít nhất hai box khác trên bản thử ở Vòng 3 trước khi nhóm giữ tệp sửa. [Nhật ký sửa](../../ket-qua/fix_log.csv)

Hai box dành cho P2 xác minh Vòng 3, tách khỏi bốn box của Vòng 2. Cột cuối là kết quả đo dự kiến từ bản thử theo ground ước lượng. P2 xác nhận bằng view Side trên task bản đã sửa trước khi điền `rechecked`.

| Frame / box | `pp_id` | Class | Đáy trừ ground, trước → sau thử |
| --- | ---: | --- | --- |
| `s01f56/p34` | 107 | Car | `0,532 → 0,092 m` |
| `s01f43/p7` | 620 | Cyclist | `0,560 → 0,120 m` |

## T6–T8 · Chờ dữ liệu thực hiện

Điền phép sửa giữ lại, QC và quyết định của từng lô khi có nhật ký T4 và mẫu QC trên đúng phiên bản cuối. P1 cùng P4 tổng hợp quyết định. Sau phản biện, ghi bằng chứng cho quyết định giữ hoặc đổi và điều nhóm bỏ sót.
