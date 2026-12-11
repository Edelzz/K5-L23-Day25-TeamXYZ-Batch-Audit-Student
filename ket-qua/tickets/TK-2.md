# TK-2 · lo4: mọi box Car nhỏ đều khoảng 15 % cả ba chiều

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-SIZE (E3 trên từng box)
- **Hiện tượng:** Trung vị Car lo4 là 3,54 × 1,49 × 1,27 m, so với 4,04 × 1,74 × 1,50 m ở 5 lô còn lại cùng model; 0 % Car lo4 nằm trong Bảng 4.3 (các lô khác khoảng 57 %). Hệ số chênh ba chiều 1,14 / 1,17 / 1,17, đều nhau và cùng chiều, nên là lỗi co giãn cả lớp chứ không phải sai số lẻ.
- **Bằng chứng:** `ket-qua/batch_report.json` mục lo4 `batch_rule_size` (`Car_lwh`, `Car_in_table`, `Car_peer_ratio_lwh`), với `rate_E3` 0,288. Lô đối chiếu có tỷ lệ cao nhất là `lo2` (0,088), bốn lô còn lại đều ≤ 0,02. P3 báo 2/2 Car soi ở Vòng 2 đều nhỏ hơn đám điểm trên hai frame. Cyclist cùng lô bình thường (97 % trong Bảng 4.3), nên lỗi chỉ ở lớp Car.
- **Ví dụ:** s03f52 p15 (pp_id 31), s04f27 p10 (pp_id 626): box Car nhỏ hơn đám điểm xe thật. s02f06 p26 (pp_id 255) dài 3,02 × rộng 1,41 × cao 1,24 m, cả ba chiều dưới mức tối thiểu Bảng 4.3.
- **Tác động:** 135 box Car trong 50 m ở lo4. Nếu Release nguyên bản, gần như mọi box Car phải sửa kích thước (mỗi cạnh lệch > 0,2 m), và model học tiếp từ nhãn này sẽ đoán xe nhỏ hơn thật.
- **Đề nghị:** Kiểm tra bước xuất kích thước của model hoặc pipeline ghi lô lo4: có hệ số nhân khoảng 0,85 áp lên dài, rộng, cao của lớp Car (anchor size hoặc hậu xử lý), trong khi đáy box vẫn giữ đúng. Thêm kiểm tra tự động: tỉ lệ Car trong Bảng 4.3 của mỗi lô phải gần các lô khác.
- **Đã làm:** `lo4_fixed.json`: `fix_lot.py --class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base`. Sau sửa Car 4,14 × 1,74 × 1,49 m, trong Bảng 4.3 61 %, `rate_E3` 0,012, đáy Car − mặt đất +0,09 m (các lô khác +0,08). P4 xác minh hai box khác ở Vòng 3 (`pp_id=324`, `156`) đều OK. Các lỗi lẻ được ghi riêng, gồm `pp_id=255` (E4) và box nghi E6 `pp_id=499`.
