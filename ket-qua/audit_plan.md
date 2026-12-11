# Kế hoạch kiểm định · Day 25

Nhóm XYZ · Lớp L2-L3 · P1 Lead Nguyễn Văn Nhất. Các giả thuyết dưới đây chỉ dựa trên số lượng box theo class. Đơn vị so sánh là class trong từng lô, với các box trong bán kính ngang 50 m.

## 1. Giả thuyết và cách bác bỏ

| Giả thuyết | Chỉ số và điều kiện bác bỏ |
| --- | --- |
| `L-Z` có thể xuất hiện ở Car của một hoặc nhiều lô. Car có 82–142 box gốc mỗi lô, đủ để lên kế hoạch đối chiếu. | Tính trung vị đáy `z − h/2` và trung vị phần dư có dấu so với ground cục bộ. Bác bỏ tín hiệu nếu phần dư trung vị có độ lớn ≤ 0,25 m hoặc sai lệch tương tự các lô khác. So thêm với đáy Car tham chiếu −1,74 m. |
| `L-SIZE` có thể xuất hiện ở Car. | So trung vị dài/rộng/cao và tỷ lệ đạt cả ba chiều theo Bảng 4.3 với cùng class ở lô khác. Bác bỏ tín hiệu nếu các trung vị nằm trong bảng và ≥ 80% box đạt cả ba chiều, hoặc tỷ lệ ngoài bảng tương tự các lô đối chiếu. |
| `L-XY` có thể tạo độ lệch cùng hướng ở Car. | Tính trung vị có dấu của độ lệch tâm box so với tâm điểm LiDAR bên trong, theo X và Y. Bác bỏ tín hiệu nếu độ lớn vector trung vị ≤ 0,30 m hoặc dưới 60% vector có hình chiếu dương theo hướng trung vị. |
| `L-YAW` có thể xuất hiện ở Cyclist. | Tính tỷ lệ lệch yaw vòng > 135° so với Car gần nhất cùng frame trong 8 m. Bác bỏ tín hiệu nếu tỷ lệ ≤ 50%. Khi vượt ngưỡng, xem camera ít nhất hai box để kiểm hướng thực tế. |

Tính mỗi chỉ số cùng mẫu số hợp lệ và số frame. Dùng tối thiểu 5 box hoặc cặp hợp lệ trên ít nhất 2 frame để đọc tín hiệu. Với `L-XY`, chỉ tính box có ít nhất 5 điểm bên trong. Đếm tỷ lệ cờ theo mã E và class, khử trùng cờ cùng mã trên cùng box. Truck và Bus chỉ có ở `lo2`, nên đối chiếu Bảng 4.3, mốc đáy và bằng chứng tại lô.

## 2. Ngân sách và chọn box

| Lô | T1 dự kiến | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Tổng** | **0** | **24** | **12** | **4** | **40** |

- Trước khi push, P3 đối chiếu lượt thực dùng ở T1. Nếu đã soi box thuộc sáu lô, cập nhật cột T1 và trừ vào dự phòng trước, rồi giảm lượt Vòng 2 còn linh hoạt.
- Vòng 1 đọc cờ và bàn giao chỉ số, class, frame, box ID. Vòng 2 ưu tiên box có sai lệch rõ nhất, mở thêm tối đa 3 box khi cần xác nhận nghi vấn, lấy từ frame khác nếu có. Với lô không có cảnh báo, chọn 2 box ngẫu nhiên từ ít nhất 2 frame nếu có, dùng seed mã nhóm và ghi lại cách rút.
- Vòng 3 kiểm ít nhất 2 box khác trên mỗi lô đã sửa. Mỗi lượt mở ghi `opened=Y`, mã vai, lý do và kết quả trong `audit_log.csv`. QC T6 dùng mẫu riêng.

## 3. Dừng và kết luận

- Dừng mở khi đủ bằng chứng nhất quán hoặc hết số lượt dành cho nghi vấn. Xác nhận lỗi lô khi số đo vượt ngưỡng, lệch rõ so với mốc phù hợp và ít nhất hai box ở các frame khác nhau thể hiện cùng sai lệch. Ghi Hold khi bằng chứng mơ hồ hoặc mẫu quá ít.
- Ghi `L-NONE` khi các phép đo đủ mẫu không cho thấy sai lệch lặp và mẫu soi đối chứng không phát hiện cùng lỗi trên nhiều box. Đưa lỗi lẻ vào ticket.
- Chỉ giữ phép sửa khi chỉ số cải thiện trên cùng phạm vi so sánh và hai box xác minh đạt. Hoàn tác khi chất lượng xấu đi. Quyết định cuối áp dụng cho phiên bản sau sửa và dựa trên QC T6.

## 4. Thay đổi sau khi push

Ghi mỗi thay đổi theo mẫu `thay đổi <hh:mm>: <nội dung> vì <lý do>`.
