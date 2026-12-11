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
| `batch_rule_xy` | L-XY | trung vị (tâm box − tâm điểm LiDAR trong box) theo x, y, box có ≥ 20 điểm | độ lớn chênh so với các lô khác > 0,20 m, cần ≥ 10 box đủ điểm |
| `batch_rule_yaw` | L-YAW (dấu hiệu) | tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | > 0,30 và > 1,5 × trung vị các lô khác, ≥ 5 cặp |
| `rule_base`, `rule_size`, `rule_points` (Day 24) | E2, E3, E6 | từng box | như starter; tỉ lệ `rate_E*` mỗi lô ghi vào `evidence` |

**Kết quả trên pre-label gốc (trước sửa):**

| Lô | Cờ | Số chính | Đánh giá |
|---|---|---|---|
| lo4 | **L-SIZE** Car | Car l/w/h = 3,54/1,49/1,27 m, 0 % trong Bảng 4.3 (các lô khác ≈ 0,57); hệ số về mức các lô khác 1,14/1,17/1,17 → `suggest_scale` 1,17 (n = 135) | rất mạnh, Cyclist cùng lô bình thường (97 % trong bảng) → phạm vi chỉ Car |
| lo6 | **L-Z** cả lô | đáy − mặt đất: Car 0,52 (các lô khác 0,08, n = 117), Cyclist 0,56 (0,12, n = 56), Pedestrian 0,87 (n = 5) → `suggest_dz` −0,44; trung vị đáy Car −1,23 m so với −1,74 m README | rất mạnh, mọi class cùng lệch một lượng |
| lo2 | L-XY Car | tâm − tâm điểm Car (0,46; 0,07) m so với (0,12; 0,02) ở các lô khác, n = 53 → `suggest_dxdy` (−0,34; −0,05). Cyclist cùng lô (0,09; −0,01) bình thường | nghi vấn: cần view Top xác nhận. lo2 cũng khác ở chỗ không có `pp_score`/`pp_id` và Car to hơn (4,39 × 1,83 m) |
| lo1 | L-XY Cyclist | `suggest_dxdy` (−0,17; 0,20) | yếu: Cyclist ít điểm, tâm điểm dễ lệch; Car cùng lô không cờ |
| lo3 | L-YAW (dấu hiệu) | Cyclist ngược 0,41 (17 cặp) so với 0,20 các lô khác | cần camera, mẫu nhỏ |
| lo6 | L-YAW (dấu hiệu) | Cyclist ngược 0,37 (27 cặp) so với 0,20 | cần camera |
| lo5 | không | Car đáy − mặt đất 0,14 m, trong ngưỡng | – |

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

- **Bản đầu của `batch_rule_ground` gắn L-Z cho lo5** chỉ vì 10 Pedestrian (đáy − mặt đất 0,49 m), trong khi Car lo5 chỉ 0,14 m. Pedestrian đứng trên vỉa hè cao hơn mặt đường quanh box, nên mặt đất ước lượng thấp hơn chân người. Sửa: class phải có ≥ min(20, nửa số box của lô) box mới được kết luận. Sau sửa lo5 hết cờ.
- **Starter `batch_rule_base` so với REF_BASE sẽ gắn L-Z nhầm cho lo1 và lo4**: trung vị đáy Cyclist −1,18 và −1,14 m so với −1,56 m README, nhưng mặt đất ở 6 frame của mỗi lô khác nhau. Nhóm giữ quy tắc này làm bằng chứng, để `batch_rule_ground` (so với mặt đất quanh box) quyết định L-Z.
- **So với các lô khác dễ báo nhầm lo2**: Car lo2 dài 4,39 m so với 4,02 m ở các lô kia, nhưng vẫn trong Bảng 4.3 và 3 chiều không lệch đều nhau. Cyclist lo2 có hệ số 0,97/0,89/1,19 (lệch ngược chiều). Thêm điều kiện "3 chiều lệch cùng chiều, đều nhau" để không gắn L-SIZE cho lo2.
- **L-YAW** dùng Car gần nhất làm hướng làn. Xe đi ngược chiều ở làn bên cạnh làm tỉ lệ nền khoảng 0,2 ở mọi lô, nên cờ lo3/lo6 chỉ là dấu hiệu, chưa phải kết luận.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Hướng thật của xe/xe đạp (E1)**: LiDAR không phân biệt đầu–đuôi. Bù bằng camera trong CVAT, mỗi lô có cờ L-YAW mở ít nhất 2 Cyclist bị ngược.
- **L-XY**: tâm điểm LiDAR lệch về phía cảm biến (chỉ thấy mặt gần), nên chỉ so tương đối giữa các lô. Bù bằng view Top: mở 3 Car lo2 nhiều điểm, xem box có lệch cùng một hướng ~0,3 m so với đám điểm không.
- **Sai class (E4), thiếu box (E5), occluded (E8)**: script không đo. Bù bằng mẫu ngẫu nhiên (seed = mã nhóm) ở mỗi lô và QC 60 box.
- **Class ít box** (Truck 11, Bus 4 ở lo2; Pedestrian ≤ 14 mỗi lô): không đủ mẫu cho quy tắc lô, chỉ xem như lỗi lẻ, ghi phiếu.

## 4. Thay đổi trong script (để kiểm lại)

- Khối `if __name__ == "__main__": main()` giữ ở cuối file, nên chạy dòng lệnh và import cùng thấy mọi quy tắc.
- `run()` chạy 2 lượt: lượt 1 tính `lot_stats` cho cả 6 lô (vào `PEERS`), lượt 2 mới chạy các quy tắc lô, để mỗi quy tắc so được với các lô còn lại.
- Đã chạy `python -m pytest -q tests`: 57/57 qua.
