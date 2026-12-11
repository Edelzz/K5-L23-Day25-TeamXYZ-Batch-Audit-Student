# T1 · Đo công sửa pre-label · Nhóm XYZ

Frame `s03f23` thuộc L1 của Day 24. Mốc đối chiếu là snapshot `r2_L1_K2.csv` trong bộ v1 khóa tại commit `1a083fa`. Pre-label lấy từ kết quả PointPillars Day 24 đã lưu. Bản sau sửa lấy từ annotation đã lưu của CVAT job `48`, task `44`. Dùng `scripts/prelabel.py cost` với `--frame s03f23` cho cả ba phép so sánh.

| So sánh | Giữ | Sửa | Xóa | Thêm | Công sửa |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pre-label → bản sửa trên CVAT | 9 | 0 | 23 | 4 | 10,9 |
| Pre-label → Day 24 v1 | 4 | 6 | 22 | 0 | 9,6 |
| Bản sửa trên CVAT → Day 24 v1 | 3 | 5 | 5 | 2 | 6,0 |

Bản lưu có 14 cuboid, trong đó 13 box nằm trong bán kính ngang 50 m dùng để tính công. So với vẽ mới 13 box, chi phí quy đổi 10,9 thấp hơn 2,1 đơn vị (16,2%). Khi dùng cùng mốc Day 24 v1, công sửa còn lại giảm từ 9,6 xuống 6,0 (37,5%).

Các số trên là đối chiếu hình học của toàn frame. Bản lưu thiếu nhiều `pp_id` ngoài dải 0–9 và có `pp_id=2` xuất hiện hai lần, nên số giữ/sửa/xóa/thêm trong bảng không đại diện cho thao tác trên riêng 10 box đầu.

`checks.py` Day 24 trả về 30 cờ cho pre-label gốc. So với v1, luật `R_DAY` bắt được E2 ở `p2`, có đáy thấp hơn 0,49 m. Script bỏ sót `p4`, có yaw lệch khoảng 180° so với v1 trong khi tâm và kích thước giữ nguyên.

## Ba box khớp bản v1

| Frame | Box ID | Class | Score | Bằng chứng |
| --- | --- | --- | ---: | --- |
| `s03f23` | `p1` | Car | 0,9441 | IoU BEV xấp xỉ 1, không vượt ngưỡng sửa khi ghép v1. |
| `s03f23` | `p6` | Car | 0,7342 | IoU BEV xấp xỉ 1, không vượt ngưỡng sửa khi ghép v1. |
| `s03f23` | `p12` | Car | 0,5530 | IoU BEV xấp xỉ 1, không vượt ngưỡng sửa khi ghép v1. |

## Ba box cần kiểm tra ngay

| Frame | Box ID | Class | Score | Bằng chứng |
| --- | --- | --- | ---: | --- |
| `s03f23` | `p2` | Car | 0,9126 | `R_DAY` báo E2, đáy thấp hơn v1 0,49 m. |
| `s03f23` | `p3` | Car | 0,8709 | `R_DAY` báo E2, đáy cao hơn v1 0,31 m. |
| `s03f23` | `p5` | Car | 0,8477 | `R_DAY` báo E2, đáy cao hơn v1 0,37 m. |

Các ví dụ trên dựa vào snapshot v1. Với Car ở frame này, score cao vẫn cần đối chiếu đáy và hướng. Kết quả trên một frame chưa đủ để suy rộng sang cả sáu lô.
