# Kế hoạch kiểm định · Nhóm XYZ

Lớp L2-L3 · P1 Lead Nguyễn Văn Nhất.

Lập lúc 14:30, trước khi xem dữ liệu box. Chỉ dùng số box theo class từ `python check_setup.py --data data --counts`:

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 |

Car có ≥ 82 box ở mọi lô, Cyclist ≥ 30, nên chỉ số lô tính chủ yếu trên Car và Cyclist. Truck, Bus và Pedestrian có quá ít box (< 15) nên không dùng riêng để kết luận lỗi cả lô.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

Ý chính: 6 lô do cùng một model tạo ra, nên lô nào bị cài lỗi sẽ lệch hẳn so với **trung vị của 5 lô còn lại**, không chỉ lệch so với số tham chiếu trong README.

- **H1 (L-Z):** có ít nhất một lô mà box Car bay lên hoặc chìm xuống cả lô, vì đây là lỗi cả lô dễ xảy ra nhất (sai offset trục z). Bác bỏ cho một lô nếu trung vị (đáy box − `ground_z`) của Car nằm trong ±0,15 m và trung vị đáy Car cách −1,74 m không quá 0,15 m.
- **H2 (L-SIZE):** có ít nhất một lô mà box Car bị co hoặc giãn theo một hệ số, vì đây là lỗi anchor hoặc scale của model. Bác bỏ cho một lô nếu trung vị dài, rộng, cao của Car đều lệch ≤ 5% so với trung vị của 5 lô còn lại, và tỉ lệ Car nằm trong Bảng 4.3 ≥ 70%.
- **H3 (L-XY):** có ít nhất một lô mà tâm box lệch cùng một hướng so với tâm các điểm LiDAR trong box, vì đây là lỗi dịch toạ độ khi xuất nhãn. Bác bỏ cho một lô nếu trung vị độ lệch theo x và theo y (box Car có ≥ 20 điểm) đều ≤ 0,15 m.
- **H4 (L-YAW):** có ít nhất một lô mà Cyclist (hoặc Car) bị quay ngược đầu hàng loạt, vì đây là lỗi model hay gặp với vật nhỏ, đối xứng. Bác bỏ cho một lô nếu tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m ≤ 1,5 × trung vị của 5 lô còn lại, hoặc ≤ 30%.
- **H5 (lỗi lẻ, không phải lỗi cả lô):** box ma (E6, < 5 điểm) và thiếu box (E5) có mặt ở mọi lô với tỉ lệ tương đương. Bác bỏ nếu tỉ lệ E6 của một lô > 2 × trung vị 5 lô còn lại. Khi đó xem lô đó như nghi lỗi (L-OTHER), không xem là lỗi lẻ.

## 2. Thống kê sẽ tính (script)

Mọi chỉ số chỉ lấy box trong bán kính ngang 50 m; class có < 5 box trong một lô thì bỏ qua ở lô đó.

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist, Pedestrian | đáy tham chiếu trong README và 5 lô còn lại | lệch tham chiếu > 0,25 m |
| Trung vị (đáy box − `ctx.ground_z`) | Car, Cyclist | 0 và 5 lô còn lại | \|lệch\| > 0,20 m → L-Z |
| Trung vị dài, rộng, cao | Car, Cyclist | trung vị 5 lô còn lại | một cạnh lệch > 8% → L-SIZE |
| Tỉ lệ box nằm trong Bảng 4.3 | Car, Cyclist | 5 lô còn lại | < 60%, hoặc thấp hơn trung vị 5 lô còn lại > 25 điểm % → L-SIZE |
| Trung vị (tâm box − tâm điểm trong box) theo x, y | Car có ≥ 20 điểm | 0 và 5 lô còn lại | \|dx\| hoặc \|dy\| > 0,20 m → L-XY |
| Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất ≤ 8 m | Cyclist | 5 lô còn lại | > 1,5 × trung vị 5 lô còn lại và > 30% → L-YAW (chỉ là dấu hiệu, phải xem camera) |
| Tỉ lệ Car lệch yaw > 135° so với Car lân cận ≤ 12 m cùng hướng làn | Car | 5 lô còn lại | > 1,5 × trung vị 5 lô còn lại → L-YAW |
| Tỉ lệ box bị cờ theo từng mã E (E2, E3, E6) | mọi class | 5 lô còn lại | > 2 × trung vị 5 lô còn lại → xem kỹ lô đó |

Ngưỡng là giá trị ban đầu. Nếu đổi sau khi chạy script thì ghi ở mục 5.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Cộng** | 0 | 24 | 12 | 4 | **40** |

T1 làm trên frame Day 24, không mở box nào của 6 lô.

P3 đối chiếu số lượt T1 với `ket-qua/audit_log.csv`. Ngân sách đếm các dòng `opened=Y`, gồm lượt soi lại ở Vòng 3. Chạy script và QC T6 không tính vào 40 lượt.

Cách rút box:
- **Lô có cảnh báo:** mở box bị lệch nặng nhất theo đúng chỉ số đã cảnh báo, rồi tối đa 2 box có cờ và 1 box ngẫu nhiên cùng class (seed `XYZ`). Ưu tiên frame khác để kiểm xem sai lệch có lặp lại. Tối đa 4 lượt/lô trong Vòng 2.
- **Lô không cảnh báo:** mở 2 box Car và 1 box Cyclist ngẫu nhiên (seed = mã nhóm), trong bán kính 30 m để đủ điểm.
- **Vòng 3 (xác minh):** với mỗi lô đã sửa, người xác minh mở ít nhất 2 box **khác** mẫu Vòng 2 để kiểm tra cải thiện.
- **Dự phòng:** 4 lượt dành cho tín hiệu mơ hồ hoặc cần kiểm lớp hiếm như Truck/Bus ở `lo2`. Nếu phát hiện T1 đã mở box thuộc sáu lô Day 25, tính các lượt đó vào T1 và trừ khỏi dự phòng trước, sau đó giảm lượt Vòng 2 nếu cần. Khi điều chuyển lượt, ghi giờ và lý do ở mục 5.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một lô:** mở tối đa 3 box có cờ và 1 box đối chứng trong ngân sách Vòng 2. Xem view bên (Side) cho L-Z/L-SIZE, view trên (Top) cho L-XY và ảnh camera cho L-YAW để xác nhận trước khi sửa cả lô.
- **Kết luận là lỗi cả lô** khi đủ cả hai điều kiện:
  - chỉ số vượt ngưỡng và lệch rõ so với 5 lô còn lại;
  - ít nhất 2/3 box mở ra thấy cùng một lỗi theo cùng một hướng, trên ít nhất hai frame.

  Khi đó sửa bằng `fix_lot.py` với tham số đo từ chỉ số (ví dụ dz = −trung vị lệch đáy). Chạy lại script để so số trước/sau trên cùng phạm vi. Hoàn tác nếu số đo hoặc hình học xấu đi.
- **Coi lô không có lỗi cả lô** khi không chỉ số nào vượt ngưỡng; vẫn mở 3 box ngẫu nhiên để tránh bỏ sót. Nếu cả 3 box không có lỗi `nang` hay `chinh` thì dừng.
- **Không đủ bằng chứng** (chỉ số vượt ngưỡng nhưng box mở ra không khớp, hoặc hết lượt): ghi Hold, không sửa cả lô, ghi lại lý do.
- **Lỗi lẻ** (box ma, thiếu box, sai class lẻ tẻ): ghi vào phiếu lỗi, không kết luận lô hỏng.
- **Quyết định cuối:**
  - Release nếu sau khi sửa không còn chỉ số nào vượt ngưỡng và QC ≥ 8 box/lô không có lỗi cả lô.
  - Rework nếu lỗi không sửa được bằng một phép dịch, xoay hay co giãn.
  - Hold trong các trường hợp còn lại.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- Hợp nhất hai bản kế hoạch. Giữ ngưỡng và phân bổ 40 lượt của bản đã push, đồng bộ tên nhóm với `TEAM.md` và bổ sung cách ghi nhật ký, kiểm chéo, hoàn tác. Giờ thay đổi được ghi trong merge commit.
- thay đổi 15:00: bổ sung thứ tự soi và ưu tiên 4 lượt dự phòng theo đề xuất P3 vì cần thống nhất cách xác nhận giữa các vòng. Phân bổ 40 lượt và các ngưỡng đã khóa được giữ nguyên.
- thay đổi 15:33: ghi nhận khác biệt giữa bảng ngưỡng T2 và script P2 `fd6f277` sau khi tái lập kết quả. Dùng các khác biệt để chọn mẫu đối chứng và kiểm trực quan trước khi chốt lỗi. Xem các ngưỡng đã triển khai trong [ghi chú script](script_note.md).
