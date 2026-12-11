# Báo cáo cá nhân · Day 25 · P2

- **MSSV:** 2A202603292
- **Họ và tên:** Lê Minh Thắng
- **Mã vai:** P2 (script đo cả lô, số liệu trước/sau sửa, máy chung giữ đủ 6 lô)

## Phần việc

- Chuẩn bị máy chung: mở gói 6 lô, tạo task CVAT lo3 (task 71 / job 70) và lo4 (task 72 / job 71).
- T2: soạn và push `ket-qua/audit_plan.md` lúc 14:52 (commit `921368c`).
- T3: viết 4 quy tắc lô trong `src/batch_checks.py`:
  - `batch_rule_ground` (L-Z): đáy so với mặt đất;
  - `batch_rule_size` (L-SIZE): kích thước so với các lô khác và Bảng 4.3;
  - `batch_rule_xy` (L-XY): tâm so với tâm điểm LiDAR, bỏ thiên lệch cảm biến;
  - `batch_rule_yaw` (L-YAW): Cyclist ngược so với Car gần nhất;

  cùng `batch_report.json`, `flags.csv`, `script_note.md`. Qua 57/57 test của repo.
- T4: thử phép sửa trong `local/` (không tốn lượt), đề xuất tham số cho nhóm; sau khi nhóm mở box xác nhận, chép `lo4_fixed.json` (Car scale 1,17 `--keep-base`) và `lo6_fixed.json` (`dz −0,44`) vào `ket-qua/`, chạy `batch_report_sau_sua.json`, kiểm chéo lo6 bằng số.
- T5: viết phiếu lỗi TK-2 (lo4 L-SIZE).
- T6: QC 18 box (lo3 bản gốc 8 box, lo4 bản sửa `lo4_fixed.json` 10 box, task 75): 16 `OK`, 2 `E6 nang` (box ma: lo3 s01f33 p3 pp_id 439 trên bụi cây; lo4 s02f27 p26 pp_id 973 box rỗng). Hai box lo3 có đáy "cao 0,63 m" (pp_id 40, 149) soi lại thấy do đoạn đường dốc làm sai ước lượng mặt đất → `OK`.
- Dùng AI: được mentor cho phép (bài lab thực hành), AI hỗ trợ viết script, đọc số liệu và xem ảnh chụp CVAT; mọi kết luận do nhóm xác nhận.


## Phiếu cá nhân (điền trước T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | P1 làm trên máy P1 (s03f23) | Pre-label → bản sửa: công 10,9; pre-label → v1: 9,6; sau sửa → v1: 6,0 | Không tham gia trực tiếp |
| Lô của tôi ở vòng 1 (lo3, lo4: đọc báo cáo script) | lo4 nghi L-SIZE Car; lo3 chỉ là dấu hiệu L-YAW Cyclist | lo4 Car 3,54 × 1,49 × 1,27 m, 0 % trong Bảng 4.3 (lô khác ≈ 57 %), hệ số 1,14/1,17/1,17 đều nhau; lo3 Cyclist ngược 0,41 so với 0,20 (17 cặp) | Mở 3 Car lo4 ở view Top/Side; mở 3 Cyclist lo3 xem camera |
| Lô của tôi ở vòng 2 (nhóm làm online, P3 soi lo3/lo4) | lo4 xác nhận L-SIZE; lo3 bác bỏ L-YAW | P3: 2/2 Car thật nhỏ hơn đám điểm ở 2 frame; 3/3 Cyclist lo3 bị cờ là E4/E6 (cây, xe đạp không người). Tôi mở 1 box lo4 (p26, pp_id 255): 3,02 × 1,41 × 1,24 m | Sửa lo4: scale 1,17 `--keep-base` (không giữ đáy thì đáy Car tụt 0,11 m) |
| Lô của tôi ở vòng 3 (lo6) | Phép sửa `dz −0,44` đạt | s01f56 p34 (Car, pp_id 107): đáy − mặt đất 0,53 → 0,09 m; s01f43 p7 (Cyclist, pp_id 620): 0,56 → 0,12 m, bằng mức các lô khác (Car 0,08, Cyclist 0,12) | CVAT lỗi 500 do ổ C đầy nên kiểm bằng số, không mở box |
| Một cảnh báo của script mà tôi cho là nhầm | L-XY ở lo2 (bản đầu) | Số thô tâm box − tâm điểm Car lo2 là 0,46 m vì LiDAR chỉ thấy mặt gần; tách hai phía cảm biến thì còn 0,16 m, các lô khác 0,03 m → hết cờ | Sửa quy tắc: lấy trung bình trung vị phía + và phía − để bỏ thiên lệch |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo4 s02f06 p26 (pp_id 255) | Tôi xếp E3 theo kích thước, nhưng P3 xem camera thấy không phải Car (E4) | Lỗi lẻ, ghi phiếu; không xoá trong bản sửa cả lô |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lo1 có cờ L-XY Cyclist sau khi bỏ thiên lệch: (0,17; −0,23) m so với ≈ 0 ở các lô khác, n = 58. Thử dịch (−0,30; +0,40) m thì hết lệch, nhưng nhóm chưa mở box lo1 để xác nhận nên chưa sửa. Kết luận nhóm (`decision.md`): lo1 **Hold**, giữ bản gốc, vì cờ L-XY chưa được soi Top/Side để xác nhận; QC 10 box lo1 có 8 lỗi `nang` (7 `E6`). Bài học: cờ script phải có người mở box xác nhận trước khi sửa cả lô, nên tôi không đưa `lo1_fixed.json` vào `ket-qua/`.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô là một sai lệch cùng hướng, cùng độ lớn, lặp trên gần như mọi box của một class trong lô, và lệch rõ so với các lô khác của cùng model. Lỗi một box chỉ là sai số lẻ mà lô nào cũng có. Ví dụ **L-Z ở lo6**: trung vị (đáy box − mặt đất quanh box) của Car là +0,52 m (n = 117), Cyclist +0,56 m (n = 56), trong khi 5 lô còn lại là +0,08 m và +0,12 m. Mọi class lệch cùng khoảng 0,44 m nên là lỗi cả lô. Người khác xác minh được bằng cách chạy `python src/batch_checks.py data` và đọc `Car_base_minus_ground` của lo6.
2. **Bằng chứng giữ hay hoàn tác sau một phép sửa:** chạy lại cùng script trên cùng phạm vi và đọc chỉ số đã gây ra cờ. Với **lo4 (scale 1,17 Car)**: tỉ lệ Car trong Bảng 4.3 0 % → 61 %, `rate_E3` 0,288 → 0,012. Cũng phải kiểm chỉ số khác không xấu đi: bản đầu không `--keep-base` làm đáy Car − mặt đất từ +0,08 xuống −0,01 m, nên tôi bỏ bản đó, dùng bản giữ đáy (+0,09 m). Sau đó người khác mở 2 box **khác mẫu Vòng 2** trên bản sửa: P4 soi s02f27 p9 và s04f07 p6, box vừa khít, đáy sát mặt đường. Đạt cả số lẫn mắt thì giữ, không thì hoàn tác và đưa bản thử về `local/`.
3. **Lô chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn **Hold** (không đủ 8 box để kết luận Release), ghi `qc_shortfall` trong `diagnosis.json` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa"), giữ Hold tới lúc nộp. `qc_sample.py` tự bù từ lô khác cho đủ 60 box. Nếu cả 6 lô cộng lại chưa tới 60 thì xem hết và ghi số thực trong `decision.md`.
