# TK-3 · Box ma (E6) và sai class (E4) từ vật tĩnh ven đường gây báo nhầm L-YAW

- **Mã:** TK-3
- **Batch:** lo3 (và lặp lại ở lo4, lo5)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** E6
- **Hiện tượng:** Model PointPillars sinh nhiều box ma (`E6`) và sai class (`E4`) cho `Cyclist`/`Car` lên cây cối, bụi cây, dải phân cách và xe đạp đỗ không người; riêng ở `lo3`, **3/3** box `Cyclist` bị cờ nghi `L-YAW` (41%, 17 cặp) khi mở camera đều là vật tĩnh/không phải Cyclist đang lưu thông, dẫn đến cảnh báo nhầm lỗi cả lô.
- **Bằng chứng:** `ket-qua/audit_log.csv` (P3 soi Vòng 2 `lo3`: 2 `E4` + 1 `E6`; P3 soi Vòng 2 `lo4`: 1 `E6` + 1 `E4`; P4 soi Vòng 2 `lo5`: 1 `E6`); `ket-qua/script_note.md` (mục 4 ghi nhận cờ `L-YAW` ở `lo3` là cảnh báo nhầm do vật tĩnh); `ket-qua/prelabel_report.md` (T1 ghi nhận 22 box thừa cần xóa trên `s03f23`).
- **Ví dụ:** `lo3` `s03f45`, `p29` (`pp_id=418`, Cyclist đặt vào cái cây); `lo3` `s01f33`, `p23` (`pp_id=802`, xe đạp không người ngồi); `lo4` `s03f52`, `p13` (`pp_id=499`, Car đặt vào dải phân cách); `lo5` `s05f19`, `p27` (`pp_id=852`, Cyclist trên bụi cây/vỉa hè).
- **Tác động:** Dù là lỗi lẻ (không làm hỏng cả lô), các box ma trên vật tĩnh làm tăng công xóa tay (tương tự Day 24: 32 lỗi `E6` ở K2 L4 và 22 box xóa ở T1) và làm nhiễu mạnh các quy tắc kiểm tra tự động như `batch_rule_yaw` khi chọn nhầm vật tĩnh làm Cyclist.
- **Đề nghị:** Đội model bổ sung hard-negative mining với cột/cây/dải phân cách/bụi cây ven đường, lọc hậu xử lý bằng ngưỡng mật độ điểm/hình học tối thiểu và nâng ngưỡng score cho lớp `Cyclist` ở vùng vỉa hè.
- **Đã làm:** Không sửa cả lô `lo3` và `lo5` (giữ `prelabel.json` gốc vì không phải lỗi hàng loạt); đã ghi nhận chi tiết trong `audit_log.csv`, `script_note.md` và `model_defect_report.md` để đội model xử lý ở vòng huấn luyện kế tiếp.
