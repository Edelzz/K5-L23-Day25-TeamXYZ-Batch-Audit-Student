# Báo cáo cá nhân Day 25 · Nguyễn Văn Nhất

**2A202603278 · P1 Lead · Nhóm XYZ, lớp L2-L3**

| Chặng | Phần tôi phụ trách | Kết quả và bằng chứng |
| --- | --- | --- |
| T1 | Xác định frame và snapshot v1, sửa và lưu job CVAT 48, tổng hợp số đo. | Frame `s03f23`, v1 từ commit Day 24 `1a083fa`. Công sửa còn lại so với v1 giảm `9,6 → 6,0` trên toàn frame. [Báo cáo T1](../../ket-qua/prelabel_report.md) |
| T2 | Chốt giả thuyết, ngưỡng, cách lấy mẫu và ngân sách cùng P3. | 40 lượt gồm 24 Vòng 2, 12 Vòng 3 và 4 dự phòng. [Kế hoạch T2](../../ket-qua/audit_plan.md) |
| T4 · Vòng 1 | Đọc báo cáo `lo1`, `lo2`, chuẩn bị đối chứng cho P2. | `lo1` có tín hiệu lệch tâm Cyclist. Phép thử dịch XY giảm lệch tâm điểm nhưng phát cờ ground mới, nên tôi giữ bản gốc để rút QC. `lo2` cần soi ba box đối chứng. [Báo cáo nhóm](group_report.md) |
| T4 · Vòng 2 | Phụ trách `lo6`, đối chiếu quan sát P4 với bản thử và bàn giao kiểm chéo cho P2. | P4 soi ba Car lơ lửng trên ba frame. Bản dịch `dz = −0,44 m` loại cờ `L-Z`, giảm E2 từ 135 xuống 71. Hai box P2 kiểm bằng số đã ghi vào nhật ký sửa. [Nhật ký audit](../../ket-qua/audit_log.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv) |
| T4 · Vòng 3 | Tiếp nhận kết quả `lo5` từ P4. | Mẫu P4 gồm một E1, một E6 và một OK. Lô giữ pre-label gốc nên không phát sinh lượt của P1 để xác minh sau sửa. |
| T5–T6 | Tổng hợp bằng chứng T5, chốt phiên bản nhãn và đối chiếu 21 mẫu trên máy P1 với cuboid trên CVAT. | Mẫu seed `XYZ` có 60 box, mỗi lô ít nhất 8. Đã ghi đủ 21/21 kết quả P1 báo. [Mẫu QC](../../ket-qua/qc.csv) |

**Cảnh báo cần đối chiếu:** Sau scale `lo4`, script báo `L-XY`. Phép scale giữ tọa độ tâm nhưng đổi tập điểm LiDAR nằm trong box. P4 xác minh hai Car và không thấy tâm lệch trên view. Ở `lo5`, P4 thấy Car `s01f40/p5` quay ngược khoảng 180° qua camera dù box không có cờ script. Tôi dùng ví dụ đó để nhắc nhóm đối chiếu hướng bằng camera khi có thể.

**Phiếu đối chiếu khi soi QC:** 21 mẫu của P1 gồm 10 box `lo1` trên job 49 và 11 box `lo2` trên job 50. AI tổng hợp số đo cho toàn bộ mẫu để chọn view Side, Top hoặc camera. Sau khi nhận kết quả từ P1, nhật ký ghi `lo1` có 7 box thừa (`E6/nang`), 1 box bay cao (`E2/nang`) và 2 box OK. Box bay cao là Cyclist `s05f39/p23` (`pp_id=676`, cuboid `4737`), với độ lệch đáy ước lượng `+1,077 m`. `lo2` có 5 box thừa (`E6/nang`) và 6 box OK, gồm `s02f22/p8` do P1 xác nhận là box thừa.

**Điều tôi còn phân vân:** Tại `lo1`, chênh lệch tâm điểm giảm sau khi dịch XY, nhưng trung vị đáy so với ground tăng từ `0,209` lên `0,314 m` do vùng lấy ground dịch theo footprint. Tôi giữ nhãn gốc và chờ kiểm trực quan. Phần tự đối chiếu sau phản biện còn chờ buổi phản biện.

## Exit ticket

1. **Phân biệt lỗi lô và lỗi box.** Lỗi lô lặp cùng kiểu trên nhiều box và frame. Ở `lo6`, `L-Z` thể hiện qua trung vị đáy cao hơn ground `0,518 m` với Car (`n=117`) và `0,555 m` với Cyclist (`n=56`), trong khi mốc các lô khác khoảng `0,079/0,116 m`. Ba Car ở ba frame được P4 soi đều lơ lửng. Một Cyclist có E1 hoặc nghi E6 là bằng chứng cấp box.
2. **Giữ hay hoàn tác.** Tôi so cùng chỉ số trước và sau, rồi kiểm hai box khác trên bản sửa. Với `dz = −0,44 m` ở `lo6`, trung vị Car giảm `0,518 → 0,078 m` và cờ E2 giảm `135 → 71` trên 192 box. Hai box khác là `s01f56/p34` và `s01f43/p7` có số đo giảm `0,532 → 0,092 m` và `0,560 → 0,120 m`. P2 kiểm bằng số. Cần soi cạnh bên trên bản cuối. Nếu chỉ số xấu đi hoặc box bị chìm khi soi, hoàn tác.
3. **QC chỉ còn 7 box.** Xem hết 7 box, chọn **Hold** và ghi `qc_shortfall` cùng nguyên nhân gốc trong `diagnosis.json`. Ghi số mẫu và lý do vào `decision.md`. Giữ Hold đến lúc nộp.
