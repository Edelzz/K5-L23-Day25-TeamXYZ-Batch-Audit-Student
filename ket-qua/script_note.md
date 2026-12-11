# Ghi chú script · Nhóm TeamXYZ

Người viết: P2. Lệnh chạy lại:

```sh
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
```

Chỉ tính box trong bán kính ngang 50 m. Mỗi chỉ số của một lô được so với **trung vị của 5 lô còn lại** (cùng model), đồng thời so với mặt đất (`ctx.ground_z`), điểm LiDAR trong box (`ctx.points_in`) hoặc Bảng 4.3. Một lô chỉ khác các lô kia mà không lệch mốc vật lý thì không bị gắn cờ. Số liệu đầy đủ của mọi lô (kể cả lô không cờ) nằm trong `evidence` / `evidence.rules` của `batch_report.json`.

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Quy tắc | Loại | Chỉ số | Ngưỡng cảnh báo |
|---|---|---|---|
| `batch_rule_base` (starter) | – | trung vị đáy z − h/2 theo class so với README | chỉ ghi bằng chứng, không gắn cờ (xem mục 2) |
| `batch_rule_ground` | L-Z | trung vị (đáy − `ground_z`) theo class | \|lệch\| > 0,20 m **và** khác trung vị 5 lô còn lại > 0,15 m, class có ≥ min(20, nửa số box của lô) box. `suggest_dz` = −(lệch − trung vị các lô khác) |
| `batch_rule_size` | L-SIZE | trung vị dài/rộng/cao và tỉ lệ trong Bảng 4.3 | ≥ 2 chiều lệch > 8 % so với các lô khác, cả 3 chiều lệch cùng chiều và đều nhau (chênh hệ số ≤ 0,10), tỉ lệ trong Bảng 4.3 thấp hơn các lô khác > 25 điểm %, class ≥ 20 box |
| `batch_rule_xy` | L-XY | (tâm box − tâm điểm LiDAR trong box) theo x và y, box có ≥ 20 điểm; **bỏ thiên lệch cảm biến**: lấy trung bình của trung vị phía + và phía − (x > 0 / x < 0; y > 0 / y < 0) | độ lớn chênh so với các lô khác > 0,20 m, cần ≥ 10 box đủ điểm |
| `batch_rule_yaw` | L-YAW (dấu hiệu) | tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | > 0,30 và > 1,5 × trung vị các lô khác, ≥ 5 cặp |
| `rule_base`, `rule_size`, `rule_points` (Day 24) | E2, E3, E6 | từng box | như starter; tỉ lệ `rate_E*` mỗi lô ghi vào `evidence` |

**Kết quả trên pre-label gốc (trước sửa):**

| Lô | Cờ | Số chính | Đánh giá |
|---|---|---|---|
| lo4 | **L-SIZE** Car | Car l/w/h = 3,54/1,49/1,27 m, 0 % trong Bảng 4.3 (các lô khác ≈ 0,57); hệ số về mức các lô khác 1,14/1,17/1,17 → `suggest_scale` 1,17 (n = 135) | rất mạnh, Cyclist cùng lô bình thường (97 % trong bảng) → phạm vi chỉ Car |
| lo6 | **L-Z** cả lô | đáy − mặt đất: Car 0,52 (các lô khác 0,08, n = 117), Cyclist 0,56 (0,12, n = 56), Pedestrian 0,87 (n = 5) → `suggest_dz` −0,44; trung vị đáy Car −1,23 m so với −1,74 m README | rất mạnh, mọi class cùng lệch một lượng |
| lo1 | **L-XY** Cyclist | tâm − tâm điểm Cyclist (0,17; −0,23) m sau khi bỏ thiên lệch, các lô khác ≈ (0,00; −0,01), n = 58; Car cùng lô (0,05; −0,06) bình thường | nghi lỗi cả lô chỉ ở Cyclist. Thử sửa trong `local/`: dịch (−0,30; +0,40) m đưa lệch về (0,04; 0,00) |
| lo2 | không (sau khi bỏ thiên lệch) | Car: số thô (0,46; 0,07) m nhưng sau khi bỏ thiên lệch còn (0,16; 0,00), các lô khác 0,03 | bản đầu gắn L-XY nhầm, xem mục 2 |
| lo3 | L-YAW (dấu hiệu) | Cyclist ngược 0,41 (17 cặp) so với 0,20 các lô khác | cần camera, mẫu nhỏ |
| lo6 | L-YAW (dấu hiệu) | Cyclist ngược 0,37 (27 cặp) so với 0,20 | cần camera |

Ghi chú lỗi lẻ: lo2 có 1 Truck ở s05f28:p26 cách cảm biến ~0 m, nghi box ma (E6), ghi phiếu.
| lo5 | không | Car đáy − mặt đất 0,14 m, trong ngưỡng | – |

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

- **Bản đầu của `batch_rule_ground` gắn L-Z cho lo5** chỉ vì 10 Pedestrian (đáy − mặt đất 0,49 m), trong khi Car lo5 chỉ 0,14 m. Pedestrian đứng trên vỉa hè cao hơn mặt đường quanh box, nên mặt đất ước lượng thấp hơn chân người. Sửa: class phải có ≥ min(20, nửa số box của lô) box mới được kết luận. Sau sửa lo5 hết cờ.
- **Starter `batch_rule_base` so với REF_BASE sẽ gắn L-Z nhầm cho lo1 và lo4**: trung vị đáy Cyclist −1,18 và −1,14 m so với −1,56 m README, nhưng mặt đất ở 6 frame của mỗi lô khác nhau. Nhóm giữ quy tắc này làm bằng chứng, để `batch_rule_ground` (so với mặt đất quanh box) quyết định L-Z.
- **So với các lô khác dễ báo nhầm lo2**: Car lo2 dài 4,39 m so với 4,02 m ở các lô kia, nhưng vẫn trong Bảng 4.3 và 3 chiều không lệch đều nhau. Cyclist lo2 có hệ số 0,97/0,89/1,19 (lệch ngược chiều). Thêm điều kiện "3 chiều lệch cùng chiều, đều nhau" để không gắn L-SIZE cho lo2.
- **Bản đầu của `batch_rule_xy` gắn L-XY nhầm cho lo2 (Car) và lo6 (Car)**: số thô (tâm box − tâm điểm) của lo2 là 0,46 m, lo6 0,27 m. LiDAR chỉ thấy mặt gần nên tâm điểm luôn lệch về phía cảm biến; lô nào nhiều xe nằm một bên thì số thô lớn. Sau khi tách hai phía và lấy trung bình, lo2 còn 0,16 m, lo6 0,06 m, nên hết cờ. Thử dịch lo2 0,34 m chỉ làm số thô giảm 0,19 m (đám điểm trong box đổi theo box), nên số thô không dùng để suy tham số sửa được.
- **Đo lại sau sửa thử lo4 (scale 1,17 quanh tâm)**: đáy Car − mặt đất từ +0,08 xuống −0,01 m vì phóng to quanh tâm làm đáy hạ ~0,11 m. Thêm `--keep-base` thì về +0,09 m, khớp các lô khác. Tham số đề xuất: `--class Car --scale-l/w/h 1.17 --keep-base`.
- **L-YAW** dùng Car gần nhất làm hướng làn. Xe đi ngược chiều ở làn bên cạnh làm tỉ lệ nền khoảng 0,2 ở mọi lô, nên cờ lo3/lo6 chỉ là dấu hiệu, chưa phải kết luận.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Hướng thật của xe/xe đạp (E1)**: LiDAR không phân biệt đầu–đuôi. Bù bằng camera trong CVAT, mỗi lô có cờ L-YAW mở ít nhất 2 Cyclist bị ngược.
- **L-XY**: tâm điểm LiDAR lệch về phía cảm biến (chỉ thấy mặt gần), nên chỉ so tương đối giữa các lô. Script đã bỏ thiên lệch bằng cách so hai phía, nhưng vẫn cần view Top: mở 3 Cyclist lo1 gần (nhiều điểm) xem box có lệch cùng một hướng ~0,5 m so với đám điểm không; mở 1–2 Car lo2 để chắc lo2 không lệch.
- **Sai class (E4), thiếu box (E5), occluded (E8)**: script không đo. Bù bằng mẫu ngẫu nhiên (seed = mã nhóm) ở mỗi lô và QC 60 box.
- **Class ít box** (Truck 11, Bus 4 ở lo2; Pedestrian ≤ 14 mỗi lô): không đủ mẫu cho quy tắc lô, chỉ xem như lỗi lẻ, ghi phiếu.

## 4. Sau khi sửa (`batch_report_sau_sua.json`)

Lệnh: `python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json`, với `lo4_fixed.json` (Car `--scale-l/w/h 1.17 --keep-base`) và `lo6_fixed.json` (`--dz -0.44`). Kết quả các cờ:

| Lô | Trước sửa | Sau sửa | Ghi chú |
|---|---|---|---|
| lo1 | L-XY Cyclist | L-XY Cyclist | chưa sửa, chờ kết quả soi của P1 |
| lo2 | – | – | |
| lo3 | L-YAW (dấu hiệu) | L-YAW (dấu hiệu) | **cảnh báo nhầm**: P3 soi camera 3/3 Cyclist bị cờ là E4/E6 (xe đạp không người, cây), không phải xe đạp quay ngược → L-NONE |
| lo4 | L-SIZE Car | L-XY Car (lệch 0,22 m) | L-SIZE hết: Car 3,54×1,49×1,27 → 4,14×1,74×1,49 m, trong Bảng 4.3 0 % → 61 %, rate_E3 0,288 → 0,012. Cờ L-XY mới là **cảnh báo nhầm của chính phép sửa**: phóng box 1,17 lần quanh tâm làm tập điểm trong box đổi, tâm điểm dịch theo (trước sửa lo4 Car (−0,06; 0,05) m, bình thường). Phép sửa không dịch x, y nên không có lỗi tâm mới. P4 soi Vòng 3 trên bản sửa (s02f27 p9 pp_id 324, s04f07 p6 pp_id 156): box vừa khít đám điểm, đáy sát mặt đường, không lệch tâm |
| lo5 | – | – | |
| lo6 | L-Z + L-YAW (dấu hiệu) | L-YAW (dấu hiệu) | L-Z hết, rate_E2 0,703 → 0,370. Xác minh số (P2) trên 2 box khác mẫu Vòng 2: s01f56 p34 (Car, pp_id 107) đáy − mặt đất 0,53 → 0,09 m; s01f43 p7 (Cyclist, pp_id 620) 0,56 → 0,12 m, bằng mức các lô khác (Car 0,08, Cyclist 0,12). L-YAW: P4 soi 1 Cyclist là lỗi lẻ (E1/E6), không đủ bằng chứng xoay cả lô |

Kiểm trực quan của P4 sau scale `lo4` tại `s02f27/p9` (`pp_id=324`) và `s04f07/p6` (`156`) đều OK. Cờ `L-XY` sau sửa có `Car_dxdy_centroid = [−0,145; 0,092] m`, nhưng P4 không thấy lệch tâm trên hai Car. Phép scale giữ tọa độ tâm và có thể đổi tập điểm LiDAR nằm trong box, đặc biệt khi chỉ thấy mặt xe hướng về cảm biến.

Bài học cho script: quy tắc L-YAW (so với Car gần nhất) nhầm khi model nhận nhầm vật tĩnh thành Cyclist; quy tắc L-XY phải đọc cùng phép sửa vừa áp (co giãn làm đổi tâm điểm).

## 5. Thay đổi trong script (để kiểm lại)

- Khối `if __name__ == "__main__": main()` giữ ở cuối file, nên chạy dòng lệnh và import cùng thấy mọi quy tắc.
- `run()` chạy 2 lượt: lượt 1 tính `lot_stats` cho cả 6 lô (vào `PEERS`), lượt 2 mới chạy các quy tắc lô, để mỗi quy tắc so được với các lô còn lại.
- Đã chạy `python -m pytest -q tests`: 57/57 qua.
