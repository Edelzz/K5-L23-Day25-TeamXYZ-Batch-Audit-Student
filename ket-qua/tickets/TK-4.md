# TK-4 · lo6: toàn bộ box bay cao hơn mặt đường khoảng 0,44 m (L-Z)

- **Mã:** TK-4
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-Z (E2 trên từng box)
- **Hiện tượng:** Toàn bộ 3 lớp chính trong `lo6` (192 box) đều bị nâng trục `z` lên cao hơn mặt đất: trung vị `base - ground_z` của Car là `+0,518 m` (lô đối chiếu `+0,079 m`), Cyclist là `+0,555 m` (lô đối chiếu `+0,116 m`), Pedestrian là `+0,873 m` (lô đối chiếu `+0,125 m`); tỷ lệ cờ `E2` lên tới `70,3%` (`135/192` box).
- **Bằng chứng:** `ket-qua/batch_report.json` mục `lo6` (`batch_rule_ground`, `Car_n_ground=117`, `Cyclist_n_ground=56`, `Pedestrian_n_ground=5`, `suggest_dz=-0.44`); `ket-qua/audit_log.csv` dòng 2–4 (P4 soi trên Job 37 thấy cả 3 box Car đều bay lơ lửng trên view bên và view trước).
- **Ví dụ:** `s01f56 p5` (`pp_id=580`, Car, `z=6,02 m` bay lơ lửng hoàn toàn); `s04f47 p14` (`pp_id=818`, Car, đáy `1,22 m`); `s03f57 p7` (`pp_id=784`, Car, view bên thấy vạch điểm mặt đất nằm dưới đáy box).
- **Tác động:** 192 box trong 50 m ở `lo6`. Nếu Release nguyên bản, đa số box (`70,3%`) vi phạm `E2` (> 0,3 m so với mặt đất), làm sai lệch hoàn toàn độ cao 3D khi huấn luyện hoặc đánh giá.
- **Đề nghị:** Đội model/pipeline kiểm tra lại phép biến đổi trục `z` (extrinsic LiDAR–mặt đất hoặc offset độ cao cảm biến) khi sinh dữ liệu/pre-label cho `lo6`; bổ sung kiểm tra tự động trung vị `z - h/2 - ground_z` theo lô.
- **Đã làm:** `lo6_fixed.json`: chạy `fix_lot.py --dz -0.44` cho toàn bộ 192 box. Sau sửa, `Car_base_minus_ground` giảm từ `+0,518 m` xuống `+0,078 m`, `Cyclist` từ `+0,555 m` xuống `+0,115 m`, `rate_E2` giảm từ `70,3%` xuống `37,0%` (`71/192`), hết cờ `L-Z` trong `ket-qua/batch_report_sau_sua.json`.
