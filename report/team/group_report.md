
# Báo cáo nhóm · Day 25 · XYZ

Lớp L2-L3 · [Phân công P1–P4](../../TEAM.md) · Tổng hợp T1–T8 dựa trên mốc T6 `c5312d8`.

## T1 · Công sửa pre-label

Trên frame Day 24 `s03f23`, công sửa để khớp v1 giảm từ **9,6** với pre-label gốc xuống **6,0** với bản lưu job 48, tức **37,5%**. Phép đối chiếu dùng toàn frame vì bản lưu có thay đổi ngoài dải `pp_id` 0–9. [Báo cáo T1](../../ket-qua/prelabel_report.md)

## T3 · Đối chiếu số liệu sáu lô

Các cờ dưới đây được tái lập khi chạy lại commit `fd6f277` trên máy chung. Đây là kết quả đo trước khi soi CVAT và chốt QC. [Báo cáo batch](../../ket-qua/batch_report.json) · [Cờ từng box](../../ket-qua/flags.csv) · [Ghi chú P2](../../ket-qua/script_note.md)

| Lô | Cờ script | Bằng chứng so với lô cùng model | Sửa giữ lại / QC / quyết định |
| --- | --- | --- | --- |
| `lo1` | `L-XY` Cyclist | Tâm box trừ tâm điểm sau hiệu chỉnh thiên lệch là `(0,172; −0,229)` m, so với `(0,012; −0,012)` m, `n=58`; độ lớn chênh khoảng `0,270` m. | Giữ pre-label gốc trong bộ hiện tại. Chờ soi Top để chốt lỗi, bản thử hết `L-XY` nhưng phát cờ mới `L-Z`. |
| `lo2` | Không cờ lô | Car có vector `(0,160; 0,001)` m, so với `(0,025; 0,049)` m, chênh khoảng `0,143` m. Tỷ lệ Cyclist hợp Bảng 4.3 là 53% so với 97%, các chiều lệch khác hướng. | Chờ mẫu đối chứng. Tách trường hợp Truck nghi E6 khỏi quyết định cấp lô. |
| `lo3` | Tín hiệu `L-YAW` Cyclist | 41% trên 17 cặp, so với mốc 20%. P2 báo P3 soi camera 3/3 trường hợp là E4/E6. | P4 giữ `L-NONE`, không sửa và không thêm lượt Vòng 3. |
| `lo4` | `L-SIZE` Car | Trung vị `3,540 × 1,486 × 1,274` m. 0% hợp Bảng 4.3 trên 135 Car, so với 57%. | Giữ `lo4_fixed.json` sau hai lượt P4 xác minh. Sau sửa hết `L-SIZE`, tỷ lệ đạt bảng lên 61%, `rate_E3` giảm 0,288 → 0,012. Chờ QC. |
| `lo5` | Không cờ lô | Trung vị đáy Car cao hơn mặt đất `0,143` m, dưới ngưỡng `0,20` m. P4 soi 3 box, thấy 1 E1, 1 E6 và 1 OK. | P4 giữ `L-NONE` và pre-label gốc. Không có bản sửa cấp lô cho P1 xác minh ở Vòng 3. |
| `lo6` | `L-Z` Car và Cyclist, tín hiệu `L-YAW` Cyclist | Đáy cao hơn mặt đất `0,518/0,555` m, so với `0,079/0,116` m (`n=117/56`). Yaw 37% trên 27 cặp, so với 20%. | `lo6_fixed.json` đã có trong `85e37a1`. Kiểm chéo bằng số đạt. Còn lượt soi Vòng 3 sau sửa và QC. |

### Khác biệt giữa bảng ngưỡng T2 và script P2

- **L-Z:** script dùng mốc vật lý `0,20 m` cùng chênh lệch `>0,15 m` giữa các lô và điều kiện đủ mẫu. Độ lệch so với đáy tham chiếu chỉ dùng làm chứng cứ. Cờ `lo6` vượt cả hai ngưỡng.
- **L-SIZE:** script yêu cầu ít nhất hai chiều lệch trên 8%, cả ba chiều lệch đều cùng hướng và tỷ lệ hợp bảng hụt hơn 25 điểm phần trăm. Vì vậy `lo4` có cờ và `lo2` cần soi đối chứng dù Cyclist xuống dưới 60%.
- **L-XY:** script dùng chuẩn vector chênh so với lô khác sau khi hiệu chỉnh thiên lệch LiDAR, xét cả Cyclist. Bảng T2 nêu ngưỡng theo từng trục trên Car. Cờ Cyclist `lo1` cần xác minh trực quan.
- **L-YAW:** hai cờ Cyclist qua ngưỡng `>30%` và `>1,5×` mốc đối chiếu. Quy tắc Car cùng làn trong dự kiến T2 chưa có trong script.

## T4 · Bàn giao của P1

P4 báo `lo6` nằm trên máy P4 tại **task 36 / job 37** (`D25-TEAMXYZ-lo6`, 6 frame, 192 cuboid). P4 xác nhận `lo5` có task gốc **60 / 64 trên máy P3** và bản mirror **38 / 39 trên máy P4**, cùng dữ liệu pre-label gốc 182 cuboid. P4 đã soi trên mirror. Task bản sửa `lo4` là **task 39 / job 40** theo bàn giao P4. Task 44 / job 48 là bộ T1 riêng.

Vòng 1 bàn giao `lo1` cho P2 kiểm hướng lệch Cyclist và `lo2` cho P2 kiểm đối chứng trước khi cân nhắc phép sửa. Ở Vòng 2, P4 mở giúp P1 bốn box trên job 37. Nhật ký dùng `reviewer=P4` cho người mở thực tế và ghi P1 là người phụ trách lô. [Nhật ký audit](../../ket-qua/audit_log.csv)

| Thứ tự | Frame / box | `pp_id` | Quan sát P4 |
| --- | --- | ---: | --- |
| 1 | `s01f56/p5` | 580 | Car lơ lửng ở view bên và trước. Đáy tuyệt đối `5,267 m`, cao hơn ground ước lượng `0,408 m`. |
| 2 | `s04f47/p14` | 818 | Car bay cao hơn mặt đường, đáy tuyệt đối `1,223 m`, cao hơn ground ước lượng `0,679 m`. |
| 3 | `s03f57/p7` | 784 | Car bay cao. View bên thấy vạch điểm mặt đất nằm dưới đáy box. |
| 4 | `s05f41/p22` | 776 | Cyclist lệch `154,5°` so với Car gần nhất. Camera cho thấy xe xung quanh cùng chiều; điểm thưa nên vẫn cần phân biệt E1 với E6. |

Ba Car trên ba frame cùng lơ lửng, củng cố `L-Z` khi đối chiếu trung vị Car và Cyclist. Cờ yaw mới có một mẫu camera. `s02f34/p8` (`pp_id=234`) là mẫu yaw thứ hai có thể soi nếu P3 điều phối lượt dự phòng. Chưa có cơ sở xoay Cyclist cả lô.

Bản sửa `lo6` với `dz = −0,44 m` giữ đủ 192 box. Trung vị đáy trừ mặt đất giảm từ `0,518` xuống `0,078 m` cho Car và từ `0,555` xuống `0,115 m` cho Cyclist, sát mốc `0,079/0,116 m` của các lô đối chiếu. Cờ E2 giảm **135 → 71**. Cờ lô `L-Z` biến mất trong lần đo lại. Giữ nguyên yaw vì cờ còn lại chỉ được đối chiếu trực quan ở một box. [Nhật ký sửa](../../ket-qua/fix_log.csv)

P2 đã kiểm chéo bằng số trên hai box khác mẫu Vòng 2. Số đo tái lập trên máy P1 từ `lo6_fixed.json` khớp với kết quả P2. CVAT máy P2 lỗi 500, nên hai phép đo này không phát sinh lượt mở và vẫn cần xem trực quan sau sửa.

| Frame / box | `pp_id` | Class | Đáy trừ ground, trước → sau sửa |
| --- | ---: | --- | --- |
| `s01f56/p34` | 107 | Car | `0,532 → 0,092 m` |
| `s01f43/p7` | 620 | Cyclist | `0,560 → 0,120 m` |

P4 xác minh trực quan `lo4` trên `s02f27/p9` và `s04f07/p6`, đúng `pp_id=324` và `156` trong tệp sửa. P4 ghi OK cả hai và không thấy lệch tâm. Do phép scale giữ tâm XY và thay đổi tập điểm bên trong box, cờ `L-XY` mới được ghi là cảnh báo nhầm của phép đo tâm điểm. Hai lượt đã đưa vào `audit_log.csv`.

Ở `lo5`, P4 ghi `s01f40/p5` (`pp_id=333`) là E1, Car quay ngược khoảng 180° theo camera mà script không gắn cờ. `s05f19/p27` (`852`) là E6, box Cyclist ma theo LiDAR và quan sát tại vỉa hè. `s02f33/p11` (`186`) là OK khi kiểm LiDAR và camera dù script gắn E2. Ba lượt này đã đưa vào `audit_log.csv` làm nguồn cho T5. P4 giữ `L-NONE` cho `lo3` và không ghi thêm lượt Vòng 3 ở lô đó.

### Phiên bản `lo1` cho QC

Thử riêng dịch 69 Cyclist `dx = −0,30 m`, `dy = +0,40 m` trên máy chung. Chỉ số tâm–điểm giảm từ `(0,172; −0,229)` xuống `(0,041; 0,001)` m, nhưng phần dư đáy–ground tăng từ `0,209` lên `0,314 m` trên 67 box có ground và phát cờ `L-Z` mới. Phép dịch giữ nguyên độ cao box, nên thay đổi này đến từ vùng ground được ước lượng sau khi dời footprint. **P1 chốt lấy pre-label gốc của `lo1` để rút QC.** Tín hiệu `L-XY` còn cần soi Top và Side. Các mẫu ứng viên `s01f29/p9` (`pp_id=56`), `s01f59/p22` (`536`) và `s03f21/p19` (`309`) chưa được tính lượt soi. Phán quyết lô sẽ dựa trên bằng chứng sau QC.

Mẫu P2 đề xuất để kiểm tra `lo1` trên ba frame khác nhau đã khớp định danh trong JSON gốc: `s03f49/p7` (`pp_id=823`), `s01f29/p37` (`339`) và `s05f39/p24` (`658`). Vector tâm box trừ tâm điểm lần lượt là `(0,263; −0,232)`, `(0,383; −0,089)` và `(0,094; −0,397)` m. Các vector này cùng dấu nhưng còn chịu ảnh hưởng của mặt vật thể mà LiDAR nhìn thấy. Với `lo2`, kiểm ba box P2 rút bằng seed `XYZ`: `s01f05/p14` Car, `s01f44/p9` Car và `s01f44/p18` Cyclist. JSON gốc của ba box này không có `pp_id`, nên dùng frame và vị trí tâm để tìm trong CVAT. Chưa có lượt soi nào được ghi từ danh sách này.

Kiểm bằng số cho sáu mẫu của P2, chưa xem trực quan. Cột lệch XY dùng độ lớn vector từ tâm điểm LiDAR bên trong box đến tâm box. Cột đáy so với ground dùng ước lượng ground cục bộ của script.

| Lô / mẫu | Lệch XY gốc → bản thử | Đáy trừ ground (bản gốc) | Ghi nhận |
| --- | ---: | ---: | --- |
| `lo1 s03f49/p7` | `0,351 → 0,102 m` | `+0,118 m` | Bản thử giảm lệch tâm điểm. |
| `lo1 s01f29/p37` | `0,394 → 0,136 m` | `+0,491 m` | E2 còn sau phép dịch XY. |
| `lo1 s05f39/p24` | `0,408 → 0,199 m` | `+0,416 m` | E2 còn sau phép dịch XY. |
| `lo2 s01f05/p14` | `0,387 m` | `+0,156 m` | Chiều cao `1,30 m`, dưới Bảng 4.3 (`1,40 m`). |
| `lo2 s01f44/p9` | `1,215 m` | `+0,107 m` | Ưu tiên soi Top vì tâm điểm lệch mạnh dù kích thước nằm trong Bảng 4.3. |
| `lo2 s01f44/p18` | `0,355 m` | `+0,046 m` | Đáy và kích thước trong ngưỡng kiểm bằng số. |

Trên trục của phép dịch thử, ba Cyclist `lo1` cùng dấu với độ lệch chiếu khoảng `0,30–0,37 m`. Số đo này chưa xác nhận lệch hình học cỡ `0,50 m` khi soi Top. Giữ nguyên nguồn nhãn QC và số lượt mở trong nhật ký.

## T5 · Bằng chứng lỗi model để P3 tổng hợp

Đối chiếu `flags.csv` với 1.060 box pre-label trong 50 m cho 516 cờ script. Mỗi ô dưới đây là **số cờ / số box** trên pre-label gốc theo khoảng cách ngang, chưa qua sửa. Cờ script và quan sát CVAT được tổng hợp riêng.

| Lô / class | Mã cờ | <15 m | 15–<30 m | 30–50 m |
| --- | --- | ---: | ---: | ---: |
| `lo4` Car | E3 | 15/28 | 18/51 | 15/56 |
| `lo5` Car | E2 | 8/29 | 13/36 | 15/58 |
| `lo5` Cyclist | E6 | 0/4 | 0/24 | 0/21 |
| `lo6` Car | E2 | 29/32 | 32/51 | 30/45 |
| `lo6` Cyclist | E2 | 9/9 | 25/31 | 6/19 |

`lo4` cho thấy Car bị co tương đối đều ở cả ba chiều, đi kèm cờ E3 qua cả ba khoảng cách. `lo6` có E2 lặp trên Car và Cyclist, giảm sau khi hạ đáy. Đây là dấu hiệu cho phép kiểm tra bước xuất kích thước và quy ước cao độ của pipeline. Chưa có bằng chứng để chốt nguyên nhân gốc cụ thể.

Hai ví dụ P4 ở `lo5` dùng được cho phiếu lỗi T5. Car `s01f40/p5` (`pp_id=333`, 3,3 m) quay ngược khoảng 180° theo `cam01/cam05`. Cyclist `s05f19/p27` (`pp_id=852`, 11,7 m) là box ma ở vỉa hè theo soi LiDAR dù script chưa gắn E6. Cả hai là quan sát lẻ trong mẫu, chưa đủ để suy ra tỷ lệ lỗi lô. Xem [nhật ký audit](../../ket-qua/audit_log.csv) để giữ nguyên nguồn quan sát.

Đối chiếu Day 24: báo cáo Gold ghi 10 E2 ở lượt K1 của L1 và 32 E6 ở lượt K2 của L4. Day 25 có cùng hai dạng lỗi trong quan sát, lần lượt là `lo6` có ba Car lơ lửng và `lo5` có Cyclist ma. Số Day 24 lấy từ kiểm chéo annotation, số Day 25 ở đây lấy từ mẫu có chủ đích, nên dùng để đối chiếu kiểu lỗi.

## T6 · Kết quả QC và quyết định

[Danh sách QC](../../ket-qua/qc.csv) có **60/60 kết quả hợp lệ** và dùng seed `XYZ`. Tệp được kiểm lại với dấu vân tay nhãn của từng lô. Kết quả gồm **41 OK, 18 E6 nặng và 1 E2 nặng**. Nhật ký audit ghi **17/40 lượt**, còn 23 lượt. QC có ngân sách riêng theo quy định bài lab.

| Lô | Tệp dùng cho QC | Mẫu | OK | E6 nặng | E2 nặng | Phán quyết |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `lo1` | pre-label gốc | 10 | 2 | 7 | 1 | **Hold** |
| `lo2` | pre-label gốc | 11 | 6 | 5 | 0 | Release |
| `lo3` | pre-label gốc | 8 | 7 | 1 | 0 | Release |
| `lo4` | `lo4_fixed.json` | 10 | 9 | 1 | 0 | Release |
| `lo5` | pre-label gốc | 11 | 7 | 4 | 0 | Release |
| `lo6` | `lo6_fixed.json` | 10 | 10 | 0 | 0 | Release |
| **Tổng** | | **60** | **41** | **18** | **1** | **5 Release, 1 Hold** |

`lo1` giữ **Hold** vì tín hiệu `L-XY` trên Cyclist chưa có kiểm trực quan xác nhận hoặc bác bỏ. Giả thuyết nguyên nhân gốc trong `diagnosis.json` là `model`. Nhóm giữ bản gốc vì thử dịch XY làm phát cờ `L-Z`. `lo2` và `lo5` lần lượt có 5/11 và 4/11 E6 trong mẫu. Nhóm giữ **Release** theo tiêu chí cấp lô vì chưa có bằng chứng về một lỗi biến đổi đồng nhất trong từng lô. Lỗi box ma xuất hiện ở nhiều lô và được ghi trong báo cáo lỗi model. `lo3` giữ Release sau khi soi camera bác bỏ tín hiệu yaw. Hai lô `lo4` và `lo6` đạt mục tiêu sửa cấp lô và dùng bản đã sửa. [Quyết định T6](../../ket-qua/decision.md) · [Chẩn đoán](../../ket-qua/diagnosis.json) · [Báo cáo lỗi model](../../ket-qua/model_defect_report.md)

## T7–T8 · Kết luận và điểm bỏ sót

Sau phản biện, hồ sơ nhóm giữ sáu phán quyết của T6. Điểm nhóm bỏ sót là **kiểm Top và Side có chủ đích cho Cyclist `lo1` trước khi khóa**, để tách lệch hình học của box khỏi sai lệch do tầm nhìn LiDAR và cách script lấy ground. Đây là giới hạn vẫn còn trong phán quyết Hold. Với cờ `L-YAW`, hướng của Car gần nhất chỉ giúp chọn mẫu soi. Ba box `lo3` khi xem camera đều là E4 hoặc E6, nên không có cơ sở xoay cả lô.

Khi kiểm lại một phép sửa, nhóm dùng cùng tập so sánh, đọc thêm chỉ số có thể xấu đi và soi mẫu khác. Ví dụ, scale giữ đáy ở `lo4` cải thiện tỷ lệ Car đạt Bảng 4.3 từ 0% lên 61%, nhưng làm thay đổi tập điểm trong box và kích hoạt cờ `L-XY`. Hai Car kiểm lại cho thấy box vẫn khớp. [Slide phản biện](../../ket-qua/present.pdf) · [Báo cáo cá nhân P1](2A202603278_NguyenVanNhat.md)
