# Day 25 · Kế hoạch thao tác cho 4 thành viên

Kiểm tra ngày 11/12/2026 trên máy đang mở repo Day 25. Giờ dưới đây theo lịch lab 14:00–18:00 của đề bài (GMT+7). P1–P4 là phân công đề xuất để nhóm điền tên và MSSV sau khi xác nhận. Tài liệu này dùng để điều phối. Bản kế hoạch kiểm định chính thức của T2 nằm ở `ket-qua/audit_plan.md`.

## 1. Dữ liệu và môi trường hiện có

| Hạng mục | Đã kiểm tra | Việc cần làm |
| --- | --- | --- |
| Tài liệu, mẫu, công cụ Day 25 | Có hướng dẫn T1–T8, rubric, mẫu biểu, starter và công cụ tự soát. `TEAM.md` còn trống, `ket-qua/` chỉ có `.gitkeep`. | P1 điền thông tin nhóm và phân công. P3 khởi tạo nhật ký từ mẫu. P2 và P4 chuẩn bị phần script và QC. |
| Gói 6 lô Day 25 | Đã chép `d25-lots.enc` từ Downloads và giải mã thành `data/lo1`–`data/lo6`. Cả 6 lô qua phần kiểm dữ liệu của `check_setup.py`, có đủ 36 frame, BIN LiDAR, JSON pre-label, calib và ZIP CVAT. Đã đối chiếu mỗi frame có PCD và 7 ảnh camera trong ZIP. | Dùng dữ liệu đã mở trên máy này. Nếu chuyển máy chung, mở gói hoặc chuyển thư mục `data/` qua kênh nội bộ rồi kiểm lại. |
| Python Day 25 | Máy có Python 3.12.10, chưa có `.venv` trong repo. `check_setup.py` báo thiếu SciPy và `cvat-sdk` trong Python hiện tại. | P2 tạo venv và cài `requirements.txt`. Soát lại SDK với phiên bản CVAT đang chạy. |
| CVAT | `localhost:8080` từ chối kết nối. Có lệnh `docker`, nhưng lần kiểm tra chưa kết nối được Docker Engine. Chưa kiểm các máy khác. | P4 khởi động CVAT trên máy đang dùng và kiểm từng máy được giao task. Nếu một máy không chạy được, chuyển lô sang máy dùng được và xếp cặp theo vòng. |
| Đầu vào T1 của Day 24 | Repo Day 24 bên cạnh có `ket-qua/checks.py`. Báo cáo Gold xác định `r2_L1_K2.csv` thuộc bộ snapshot v1, có 10 nhãn ở `s03f23`. Gói `local/ta_L1/TH6057-L1-cvat.zip` có `s03f23.pcd` và 7 ảnh camera tương ứng. Thư mục VF tại `D:/Datasets/VF_data/Data-VF` có BIN khớp chỉ số frame theo `checks.py`. | P1 xác nhận với Coach frame và CSV v1 được dùng. P4 chuẩn bị task 3D một frame bằng dữ liệu cục bộ. |
| PointPillars T1 | Đã thấy `local/ta_L1/day14/scripts/pp_prelabel.py`, checkpoint `epoch_160.pth` và `local/ta_L1/pp_L1.json` chứa 32 dự đoán thô cho `s03f23`. Chưa xác minh môi trường suy luận và cấu hình `best_config.json`. | P2 thử sinh lại pre-label. Nếu môi trường chưa chạy được, xin Coach xác nhận dùng pre-label đã lưu hoặc cấp frame chuẩn bị sẵn. |
| Dữ liệu đối chiếu T5 | Có số liệu Day 24 trong `ket-qua/gold_report.md`, `script_report.md` và các nhật ký. | P3 trích ít nhất hai điểm yếu có số. Ví dụ K1 L1 có 10 E2 và K2 L4 có 32 E6 trong Vòng 1. Chờ số liệu Day 25 để đối chiếu. |
| Git và thông tin lớp | Repo có `origin` và `upstream`, nhánh đang dùng là `main`. Chưa xác minh quyền push, cộng tác viên, chế độ public và hạn LMS thực tế. | P1 đối chiếu tên fork theo `SUBMISSION.md` và xác nhận mã nhóm, lớp/level, bốn MSSV, quyền push và hạn LMS. P4 xác nhận tài khoản CVAT trên các máy dùng lab. |

**Kết luận**

Đủ dữ liệu Day 25 để bắt đầu T2 và chuẩn bị chạy T3. Máy này vẫn cần SciPy, `cvat-sdk` và CVAT trước khi kiểm toàn bộ môi trường và tạo task. T1 còn cần xác nhận của Coach về frame và CSV Day 24.

## 2. Phân vai và chia máy

| Vai | Việc chính | Kết quả bàn giao |
| --- | --- | --- |
| **P1** | Điều phối, giải thích quy định, chủ trì T2, tổng hợp báo cáo nhóm, push và gắn tag. | `TEAM.md`, `audit_plan.md`, `group_report.md`, xác nhận mốc Git. |
| **P2** | Môi trường Python, PointPillars T1, script đo lô, hỗ trợ phép sửa và kiểm số trước/sau. | `src/batch_checks.py`, `batch_report.json`, `flags.csv`, `script_note.md`, `batch_report_sau_sua.json`. |
| **P3** | Quản ngân sách 40 lượt, hợp nhất nhật ký, tổng hợp lỗi model và phiếu lỗi. | `audit_log.csv`, `fix_log.csv`, `model_defect_report.md`, ít nhất 3 ticket. |
| **P4** | Điều phối CVAT và QC, xác thực phiên bản annotation, tổng hợp quyết định. | Bảng máy/task/job, `qc.csv`, `decision.md`, `diagnosis.json`, bản sửa quyết định nếu có. |

Phân máy đề xuất nếu cả bốn máy chạy được CVAT. Máy P2 giữ đủ dữ liệu `lo1`–`lo6` để chạy script và QC. Task gốc mặc định đặt theo bảng. Nếu đổi máy, P4 cập nhật bảng bàn giao để người đến sau tìm đúng task/job.

| Máy ban đầu | Task CVAT gốc | Vòng 1 đọc số | Vòng 2 soi và sửa | Vòng 3 xác minh |
| --- | --- | --- | --- | --- |
| P1 | `lo1`, `lo2` | P1 | P2 | P3 |
| P2 | `lo3`, `lo4` | P2 | P3 | P4 |
| P3 | `lo5` | P3 | P4 | P1 |
| P4 | `lo6` | P4 | P1 | P2 |

P4 ghi `lô, máy, task gốc, job, task bản đã sửa, tên tệp cuối` trong `local/`. Task để xem bản sửa dùng cùng media của lô, đặt tên riêng và để task gốc phục vụ đối chiếu. Người nhận lô ngồi máy có task đó. Mỗi người tự ghi phiếu cá nhân từ T1 và từng vòng T4 trước khi xem đáp án.

## 3. Trước giờ lab và nhận lô (14:00–14:10)

1. **P1** xác nhận fork public, quyền collaborator và tên repo theo mẫu `K5-<Level>-DAY25-<TenNhom>-Batch-Audit`. Điền `TEAM.md`. Dùng gói `d25-lots.enc` đã chép vào repo. Nếu máy chung là máy khác, chép gói sang máy đó hoặc tải từ [Release `d25-lots-v1`](https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/tag/d25-lots-v1).
2. **P2** chạy ba lệnh đầu dưới đây trên máy chung. Thành viên dùng Python tại máy khác cũng làm tương tự. Trên máy này, `data/` đã mở nên bỏ qua lệnh `unlock`. Trên máy mới dùng lệnh đó nếu chưa có `data/`. Chạy lệnh kiểm tra cuối và nếu SDK lệch nhánh CVAT, dùng đúng lệnh cài mà `check_setup.py` in ra rồi kiểm lại.

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe -X utf8 check_setup.py
   .\.venv\Scripts\python.exe -m labkit.vault unlock d25-lots.enc --out data
   .\.venv\Scripts\python.exe -X utf8 check_setup.py --data data --cvat-url http://localhost:8080
   ```

3. **P3** tạo `local/`, `ket-qua/tickets/` và chép mẫu `audit_log.csv`, `fix_log.csv`, `prelabel_report.md`. Giữ một bản chính của hai nhật ký. Các vai khác gửi dòng theo mẫu hoặc giữ tệp riêng trong `local/` để hợp nhất, tránh cùng ghi một CSV.
4. **P4** kiểm Docker/CVAT từng máy, chuẩn bị bảng task và xác nhận quyền đăng nhập. Sau khi máy chung đã kiểm đủ sáu lô, chuyển các lô được giao qua kênh nội bộ. Mỗi máy kiểm phần dữ liệu ở máy đó, thêm `--lots lo1 lo2` hoặc các lô tương ứng. Mỗi người tạo đúng task được giao. Ví dụ lệnh của máy P1 khi venv đã kích hoạt và đã thay `MA_NHOM`, `TAI_KHOAN`:

   ```powershell
   python scripts/prelabel.py create --group MA_NHOM --lot 1 --lot 2 --host http://localhost:8080 --user TAI_KHOAN
   ```

5. **P4** xác nhận cả sáu task có đủ frame và pre-label, ghi task/job ID. **P1** chốt bàn giao. Gói mã hóa, media, calib, pre-label gốc, nhãn tham chiếu và mật khẩu lưu tại máy. Trước mỗi push, P1 kiểm danh sách đã stage bằng `git diff --cached --name-only`.

## 4. T1 · Đo công sửa trên một frame Day 24 (14:10–14:40)

1. **P1** chốt một frame và CSV v1 với Coach. Ứng viên đã kiểm nguồn là `s03f23` và `ket-qua/snapshots/r2_L1_K2.csv` của Day 24. Chép CSV đã được xác nhận vào `local/day24_v1.csv`.
2. **P2** ở repo Day 14 với môi trường PointPillars, chạy `python scripts/pp_prelabel.py --data D:/Datasets/VF_data/Data-VF --frames s03f23 --out day25_t1_pp.json`, thêm `--config best_config.json` nếu có cấu hình nhóm. Chép output thành `local/t1_pp.json` ở Day 25. Nếu dùng `pp_L1.json` đã lưu theo xác nhận của Coach, trích đúng frame đã chốt vào `local/t1_pp.json` và ghi nguồn vào báo cáo.
3. **P4** tạo task 3D một frame với nhãn `templates/cvat_labels.json`, tải PCD và camera tương ứng. Thay `123` bằng task ID thực tế rồi chạy hai lệnh dưới. Cả nhóm cùng xem. P4 thao tác giữ/sửa/xóa 10 box đầu theo `pp_id`, ghi trường hợp thiếu box và lưu job. **P3** ghi ví dụ tin/chưa tin, ưu tiên giữ đủ frame, `pp_id`, class, score và lý do.

   ```powershell
   python scripts/prelabel.py push local/t1_pp.json --host http://localhost:8080 --user TAI_KHOAN --task 123
   python scripts/prelabel.py to-csv local/t1_pp.json --out local/t1_pre.csv
   ```

4. **P2** thay `456` bằng job ID thực tế rồi xuất snapshot và chạy ba so sánh dưới đây. Dòng cuối chạy `checks.py` Day 24 từ thư mục gốc Day 25 với cấu trúc thư mục hiện có trên máy đã kiểm.

   ```powershell
   python scripts/quality_3d.py fetch-job --host http://localhost:8080 --user TAI_KHOAN --job 456 --out local/t1_final.csv
   python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s03f23
   python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s03f23
   python scripts/prelabel.py cost local/t1_final.csv local/day24_v1.csv --frame s03f23
   python -X utf8 ../K5-L23-Day24-TeamXYZ-Cuboid-Chain-Student/ket-qua/checks.py local/t1_pre.csv --data-vf D:/Datasets/VF_data/Data-VF --out local/t1_flags.csv
   ```

5. **P1** hoàn thành `prelabel_report.md` với ba bộ số giữ/sửa/xóa/thêm, công sửa, phạm vi 10 box đã xem, so với vẽ mới, 3 box tin và 3 box chưa tin, một lỗi script Day 24 bắt được và một lỗi bỏ sót. **P3** chỉ trừ ngân sách 40 nếu trong T1 có mở box thuộc sáu lô Day 25, mỗi lần mở một dòng `opened=Y`.

## 5. T2 · Khóa kế hoạch kiểm định (14:40–15:00)

1. **P2** chạy `python check_setup.py --data data --counts` trên máy chung. **P4** cung cấp danh sách frame. T2 chỉ xem số lượng box theo class và danh sách frame. Chốt giả thuyết và ngưỡng trước khi chạy đo toàn lô.

   | Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng box |
   | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
   | `lo1` | 6 | 142 | 69 | 9 | 0 | 0 | 220 |
   | `lo2` | 6 | 82 | 34 | 14 | 11 | 4 | 145 |
   | `lo3` | 6 | 138 | 38 | 7 | 0 | 0 | 183 |
   | `lo4` | 6 | 135 | 30 | 5 | 0 | 0 | 170 |
   | `lo5` | 6 | 123 | 49 | 10 | 0 | 0 | 182 |
   | `lo6` | 6 | 128 | 59 | 5 | 0 | 0 | 192 |
   | **Tổng** | **36** | **748** | **279** | **50** | **11** | **4** | **1.092** |

   Số đếm lấy trực tiếp từ pre-label gốc. Truck và Bus chỉ có ở `lo2`, vì vậy dùng Bảng 4.3 và bằng chứng tại lô khi xem hai class này.

2. **P1** chép `templates/audit_plan.md` vào `ket-qua/` và điền ít nhất ba giả thuyết. **P2** đề xuất chỉ số và điều kiện bác bỏ. Khi có số lượng, chọn class/lô đủ mẫu để ghi cụ thể. Các ngưỡng dưới đây là gợi ý để nhóm chốt ở T2.

   | Giả thuyết | Đo và bác bỏ |
   | --- | --- |
   | `L-Z` trên một class | Đo trung vị đáy `z − h/2`, độ lệch có dấu so với mặt đất quanh box và mốc cùng class trong README. Ví dụ, dùng ≥ 5 ước lượng ground hợp lệ, bác bỏ tín hiệu nếu trị tuyệt đối của trung vị độ lệch ground ≤ 0,25 m hoặc các lô đối chiếu có mức lệch tương tự. |
   | `L-SIZE` trên một class | Đo trung vị từng chiều và tỷ lệ hợp Bảng 4.3. Ví dụ, bác bỏ tín hiệu nếu các trung vị nằm trong bảng và ≥ 80% box cùng class hợp cả ba chiều. Đối chiếu class ở lô khác trước khi kết luận. |
   | `L-XY` trên một class | Đo vector lệch XY giữa tâm box và tâm điểm trong box. Ví dụ, với ≥ 5 box đủ điểm, bác bỏ tín hiệu nếu độ lớn của vector trung vị ≤ 0,30 m hoặc sai lệch thiếu hướng lặp. Kiểm vật bị che và thiên lệch do một mặt vật có nhiều điểm. |
   | `L-YAW` trên Cyclist | Tính tỷ lệ lệch yaw > 135° với Car gần nhất trong 8 m, dùng góc vòng 0–360°. Ví dụ, với ≥ 5 cặp hợp lệ, bác bỏ tín hiệu của quy tắc nếu tỷ lệ ≤ 50%. Nếu có tín hiệu, xem camera cho ít nhất hai box và xét hướng di chuyển thực tế. |

3. **P3** chốt 40 lượt, kể cả T1 nếu đã dùng. Phương án mặc định khi T1 chỉ dùng frame Day 24:

   | Lô | T1 | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
   | --- | ---: | ---: | ---: | ---: | ---: |
   | `lo1` | 0 | 4 | 2 | 1 | 7 |
   | `lo2` | 0 | 4 | 2 | 1 | 7 |
   | `lo3` | 0 | 4 | 2 | 1 | 7 |
   | `lo4` | 0 | 4 | 2 | 1 | 7 |
   | `lo5` | 0 | 4 | 2 | 0 | 6 |
   | `lo6` | 0 | 4 | 2 | 0 | 6 |
   | **Tổng** | **0** | **24** | **12** | **4** | **40** |

   Vòng 2 mở một box ưu tiên rồi tối đa ba box thêm để xác nhận nghi vấn, ưu tiên frame khác. Lô không có cảnh báo dùng mẫu ngẫu nhiên có seed để kiểm bỏ sót. Vòng 3 giữ ít nhất hai lượt cho mỗi lô đã sửa để xem những box khác. Nếu T1 đã tiêu lượt, trừ trước vào dự phòng rồi giảm các lượt Vòng 2 còn linh hoạt. Ghi giờ và lý do khi đổi kế hoạch sau mốc push.
4. **P4** đọc lại quy tắc dừng và bàn giao. Dừng khi đã có bằng chứng nhất quán, đã hết mức soi xác nhận hoặc không thể phân biệt lỗi lô với sai số tự nhiên. Mẫu quá ít hoặc bằng chứng mơ hồ đưa vào nhóm cần kiểm thêm khi chọn Hold. **P1** chạy `python -m labkit --checkpoint plan`, stage `ket-qua/audit_plan.md`, commit, push trước **15:00**, rồi kiểm bản trên GitHub.

## 6. T3 · Viết và chạy script (15:00–15:50)

1. **P2** mở `src/batch_checks.py`, dùng lại `class_table`, `ctx.ground_z`, `ctx.points_in` và `ctx.neighbors`. Cài quy tắc batch theo số đo T2 cho từng class. Giữ mẫu số và số box/cặp hợp lệ, đánh dấu thiếu dữ liệu, lưu phạm vi và chỉ số để tái kiểm. Xuất tỷ lệ box bị cờ theo từng mã E, mỗi box chỉ tính một lần trên mỗi mã. Ghi rõ mã nào script chưa đo được. Đối chiếu các lô cùng class sau khi có thống kê của cả sáu lô.
2. **P3** chuẩn bị bảng chứng cứ `lô, class, frame, box_id, cờ, chỉ số`, cộng số lượng theo khoảng cách `<15`, `15–<30`, `30–50` m. **P4** chuẩn bị cách định vị `frame + box_id` rồi tra `pp_id` trên CVAT. **P1** rà ngưỡng, lớp hiếm và các trường hợp dễ báo nhầm do thiếu điểm, đường dốc hoặc xe đi khác hướng.
3. **P2** chạy script, kiểm report có đủ sáu lô và giữ bảng thống kê để so trước/sau. Cả nhóm xem vài ví dụ từ số liệu script để chuẩn bị danh sách Vòng 1. **P2** điền `script_note.md` với ngưỡng, đường dẫn bằng chứng, hạn chế và chỗ cần xác minh. Bổ sung cảnh báo nhầm/bỏ sót khi có bằng chứng, trước khi khóa bài.

   ```powershell
   python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
   python -m labkit --checkpoint script
   ```

## 7. T4 · Ba vòng soi, sửa và xác minh (15:50–16:45)

1. **15:50–16:00, Vòng 1.** P1 đọc `lo1/lo2`, P2 đọc `lo3/lo4`, P3 đọc `lo5`, P4 đọc `lo6`. Mỗi người bàn giao nghi vấn, class, mẫu số, chỉ số lô và mốc đối chiếu, kèm danh sách `frame/box_id` và lý do ưu tiên. Vòng này đọc báo cáo script.
2. **16:00–16:25, Vòng 2.** P1 nhận `lo6`, P2 nhận `lo1/lo2`, P3 nhận `lo3/lo4`, P4 nhận `lo5`. Kiểm lượt còn lại với P3, mở box trên task đúng lô. Dùng view bên để kiểm đáy/độ cao, LiDAR để kiểm kích thước và tâm, camera để kiểm yaw. Ghi ngay `lot, frame, box_id, class, pass, reviewer, opened, code, level, scope, fixed, note`. Một lần mở ghi một dòng `opened=Y`. Mã box dùng `OK` hoặc `E1`–`E8`; nghi vấn `L-*` ghi trong nhận xét/bằng chứng của lô.
3. **Người sửa của Vòng 2** đo tham số theo class đã xác nhận. Dùng `--class` khi lỗi chỉ lặp trên một class, `--dx/--dy/--dz` theo mét, `--dyaw` theo radian, `--scale-l`, `--scale-w`, `--scale-h` theo hệ số, `--keep-base` nếu cần giữ đáy khi đổi chiều cao. Chạy `python scripts/fix_lot.py -h` để xem đúng lựa chọn. Xuất bản thử vào `local/`, đo lại với cùng quy tắc và quần thể so sánh. Nếu sửa tay trên CVAT, export từ job có đủ mọi frame bằng `quality_3d.py fetch-job --from-lot ... --out-lot-json ...`. Ghi mỗi phép sửa một dòng `fix_log.csv`, gồm phạm vi, tham số, lý do, số box, số trước/sau. Bàn giao tệp thử và task đã nạp đúng bản đó cho Vòng 3. Ví dụ dưới đây chỉ minh họa cú pháp. Thay lô, class, tham số và task ID bằng kết quả thực tế.

   ```powershell
   python scripts/fix_lot.py data/lo3/prelabel.json --class Car --dz -0.4 --out local/lo3_fixed.json
   python src/batch_checks.py data --fixed local --out local/batch_report_thu.json
   python scripts/prelabel.py push local/lo3_fixed.json --host http://localhost:8080 --user TAI_KHOAN --task 789
   ```
4. **16:25–16:40, Vòng 3.** P1 xác minh `lo5`, P2 xác minh `lo6`, P3 xác minh `lo1/lo2`, P4 xác minh `lo3/lo4`. Mỗi lô đã sửa mở ít nhất hai box khác với mẫu xác nhận, ghi hai lượt vào nhật ký. So số đo và hình học trước/sau, ghi `rechecked`. Giữ phép sửa nếu cải thiện và kiểm chéo đạt. Hoàn tác nếu chỉ số hoặc hình học xấu đi, chuyển bản thử về `local/`. P4 đánh dấu task hiển thị đúng phiên bản cuối để T6 dùng.
5. **16:40–16:45.** P3 hợp nhất nhật ký, so số lượt theo lô và reviewer với kế hoạch. P2 gom các bản giữ lại vào `ket-qua/lo<n>_fixed.json` trên máy chung và chạy báo cáo cuối. Lô giữ nguyên dùng `data/lo<n>/prelabel.json`. P1 kiểm mốc audit.

   ```powershell
   python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
   python scripts/audit_report.py ket-qua/audit_log.csv
   python -m labkit --checkpoint audit
   ```

## 8. T5 · Báo cáo lỗi model (16:45–17:10)

1. **P3** điền `model_defect_report.md` từ thống kê và audit. Ghi số theo `lô × class × khoảng cách`, mẫu số và nguồn, phân biệt cờ script với lỗi đã được soi. Đối chiếu ít nhất hai điểm yếu có số của nhóm Day 24. Nêu nguyên nhân gốc kèm bằng chứng và các khoảng cách/class còn ít mẫu.
2. **P1, P2, P4** mỗi người dự thảo một ticket thật từ chứng cứ đã có. Mỗi ticket ghi một vấn đề, mức lỗi, số lượng/phạm vi, ví dụ frame/box, nguồn bằng chứng, tác động, đề nghị và phần nhóm đã sửa. **P3** soát lại và chốt tối thiểu 3 `tickets/TK-*.md`.
3. **P4** chuẩn bị task cuối, bộ lọc `pp_id` và cách chia QC để vào T6 có thể soi ngay. **P1** mở sẵn bảng quyết định sáu lô và ghi các trường có thể lấy từ T4. Cả nhóm hoàn thiện ghi chép cá nhân trước T7.

## 9. T6 · QC, quyết định và khóa bài (17:10–17:25)

1. **P4** trên máy chung rút mẫu từ tệp cuối của từng lô bằng mã nhóm làm seed. Chuẩn bị phân theo task và chia lượng việc thực tế cho cả bốn người. Ưu tiên người đã xác minh ở Vòng 3. Tổ chức bàn giao/đổi máy nếu cùng lúc cần kiểm hai lô trên một máy. Mục tiêu trung bình khoảng 15 box/người khi có đủ 60 mẫu.

   ```powershell
   python scripts/qc_sample.py draw data --group MA_NHOM --fixed ket-qua --out ket-qua/qc.csv
   ```

2. **Cả bốn người** mở đúng task cuối. Với mỗi `frame + pN`, lấy box thứ N (từ 1) trong JSON cuối của frame rồi tra `pp_id` trong CVAT. Điền vai, `OK` với `level` trống hoặc mã `E1`–`E8` và `nang/chinh/nhe`. Giữ `lot_sha256` theo mẫu đã rút. QC nằm trong bán kính ngang 50 m, tối thiểu 60 box hợp lệ và ≥ 8/lô khi có đủ. QC không tính vào 40 lượt audit. Nếu tệp cuối đổi sau khi rút, rút mẫu mới ra tệp riêng và kiểm lại theo mẫu mới trước khi thay CSV.
3. **P4** hợp nhất QC theo đúng thứ tự/cột mẫu, rồi chạy `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`. Lô còn dưới 8 box hợp lệ thì soi hết, ghi `qc_shortfall` trong `diagnosis.json` và giữ Hold đến lúc nộp. Nếu cả sáu lô có dưới 60 box hợp lệ, soi hết và ghi số thực trong `decision.md`.
4. **P1 + P4** chốt sáu quyết định dựa trên bằng chứng sau sửa. Release khi lô dùng được, kể cả vài lỗi lẻ cần ticket. Hold khi thiếu bằng chứng hoặc thiếu mẫu. Rework khi lỗi cả lô còn lặp rõ trên class đủ mẫu và lệch so với lô cùng model. Nếu một sai lệch lặp tương tự qua các lô cùng model, ghi trong báo cáo lỗi model. Ghi seed, số box, số lỗi và lý do vào `decision.md`. Ghi đủ sáu lô trong `diagnosis.json`, tổng `opened` khớp nhật ký, `final_file` đúng tên `_fixed.json` hoặc rỗng nếu giữ bản gốc. Hold/Rework có `root_cause` thuộc `nhãn`, `model`, `cảm biến`, `quy trình`.
5. **P1** chạy lần lượt, chỉ tiếp tục khi lệnh trước thành công. Kiểm tag trên fork lúc **17:25**.

   ```powershell
   git add TEAM.md src ket-qua
   git diff --cached --name-only
   python -m labkit --checkpoint lock
   git commit -m "Lock Day 25 audit"
   git tag lock-d25
   git push --atomic origin HEAD refs/tags/lock-d25
   ```

## 10. T7–T8 · Phản biện và nộp

1. **17:25–17:40, T7.** Khi Coach công bố đáp án, mỗi người đối chiếu phiếu cá nhân và ghi điều bỏ sót hoặc quyết định đã đổi vào slide 4. P2 đối chiếu cờ đúng/nhầm. P3 chuẩn bị số ngân sách và ví dụ. P4 chuẩn bị số QC cho từng lô. P1 tổng hợp điểm cần bảo vệ.
2. **17:40–18:00, T8.** P1 trình bày trong 3 phút. P2 trả lời về script và phép sửa, P3 về ngân sách và ticket, P4 về QC và quyết định. Khi chất vấn nhóm bạn, chuẩn bị tối đa 4 câu, ít nhất 2 câu dẫn số từ báo cáo hoặc nhật ký. Dùng `chưa kiểm` khi chưa có bằng chứng.
3. **Sau phản biện**, P4 ghi `verdict_revised.json` nếu đổi quyết định, có số và `root_cause` riêng nếu quyết định mới là Hold/Rework. Giữ các tệp đã khóa theo `lock-d25`. P1 ráp `present.pdf` trong `ket-qua/` gồm 5 slide: lô hỏng và số liệu, ngân sách, cờ đúng/nhầm, quyết định và điều bỏ sót, bài học về độ tin cậy của model. Slide dùng bảng, biểu đồ, sơ đồ. P1 hoàn thành `report/team/group_report.md` bằng bảng sáu lô có liên kết bằng chứng.
4. **Mỗi thành viên** nộp một `report/team/<MSSV>_<HoTen>.md`, có phần việc và ba câu exit ticket về lỗi cả lô, bằng chứng giữ/hoàn tác và xử lý lô có bảy box QC. P1 rà bốn báo cáo khớp MSSV trong `TEAM.md`, rồi khóa lần cuối.

   ```powershell
   git add ket-qua report/team
   git diff --cached --name-only
   python -m labkit --checkpoint submit
   git commit -m "Submit Day 25"
   git tag submit-d25
   git push --atomic origin HEAD refs/tags/submit-d25
   ```

5. **Cả bốn người** tự nộp URL fork public lên LMS. Ca 14:00–18:00 có hạn mặc định 11:59 GMT+7 ngày hôm sau, theo `SUBMISSION.md`. Dùng hạn Coach công bố nếu khác.

## Tài liệu dự án

- [Hướng dẫn chung](../README.md) · [Quy định](../RULES.md) · [Phân vai](../TEAM.md) · [Lệnh từng chặng](../ngay-25/lab-25.md) · [Đồng hồ](lab/timer-lab-25.html)
- [Mốc tự soát](../CHECKPOINTS.md) · [Rubric](../RUBRIC.md) · [Nộp bài](../SUBMISSION.md) · [Phiếu cá nhân](../ngay-25/phieu-ca-nhan.md)
