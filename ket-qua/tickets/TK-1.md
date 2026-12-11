# TK-1 · lo6: Toàn bộ box bay cao khỏi mặt đường ~0,44 m (L-Z)

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ 192 box (mọi class) của `lo6` bị dịch lên cao hơn mặt đường khoảng `0,44–0,55 m`: trung vị `đáy − ground_z` của `Car = +0,518 m` (n = 117, các lô khác `+0,079 m`), `Cyclist = +0,555 m` (n = 56, các lô khác `+0,116 m`), `Pedestrian = +0,873 m` (n = 5), đẩy `rate_E2` lên **70,3%** (135/192 box).
- **Bằng chứng:** `ket-qua/batch_report.json` (mục `lo6`, `batch_rule_ground`, `suggest_dz = -0.44`); `ket-qua/audit_log.csv` (P4 soi giúp P1 trên job 37 xác nhận 3/3 Car trên 3 frame khác nhau đều có đáy lơ lửng rõ trên view bên và vạch điểm mặt đất nằm dưới đáy box); `ket-qua/fix_log.csv` (dòng `lo6`).
- **Ví dụ:** `s01f56`, `p5` (`pp_id=580`, Car); `s04f47`, `p14` (`pp_id=818`, Car, đáy tuyệt đối cao bất thường); `s03f57`, `p7` (`pp_id=784`, Car).
- **Tác động:** Ảnh hưởng **192/192 box** của `lo6` trên mọi cự ly (ngay ở `< 15 m`, 29/32 Car và 9/9 Cyclist bị cờ). Nếu Release nguyên bản gốc sẽ sai hoàn toàn tọa độ cao độ 3D và làm hỏng ước lượng khoảng cách/va chạm.
- **Đề nghị:** Kiểm tra lại tham số hiệu chuẩn trục `z` (extrinsic LiDAR-to-ground) hoặc phép chuyển hệ tọa độ khi xuất pre-label cho `lo6`.
- **Đã làm:** Nhóm đã sửa toàn lô trong `ket-qua/lo6_fixed.json` bằng `fix_lot.py --dz -0.44` (192 box). Sau sửa (`batch_report_sau_sua.json` và `script_note.md`): hết cờ `L-Z`, `rate_E2` giảm từ `0,703` xuống `0,370`, `Car đáy − ground_z` về `+0,078 m`, `Cyclist` về `+0,115 m`; P2 đã kiểm chéo bằng số trên 2 box khác mẫu Vòng 2 (`s01f56/p34 pp_id=107` từ `+0,532` về `+0,092 m`; `s01f43/p7 pp_id=620` từ `+0,560` về `+0,120 m`).
