# Báo cáo cá nhân Day 25 · Nguyễn Tiến Đạt

**2A202603289 · P4 Điều phối CVAT & QC · Nhóm XYZ, lớp L2-L3**

| Chặng | Phần tôi phụ trách | Kết quả và bằng chứng |
| --- | --- | --- |
| Bước 0 · Chuẩn bị | Kiểm Docker/CVAT local (`datvip`), giải mã `d25-lots.enc`, tạo task gốc `lo6`, lập bảng điều phối `local/task_map.csv`. | Đủ 6 lô (`check_setup.py` đạt); task `lo6` (`D25-TEAMXYZ-lo6`, Task `36`, Job `37`, `192` cuboid). |
| T1 | Tạo task 3D 1 frame Day 24 (`s05f09`, Task `37`, Job `38`), thao tác 10 box đầu (`pp_id` 0–9), đối chiếu `checks.py` với `Data-VF`. | Giữ 8, sửa 2 (`pp_id=5, 6` hụt chiều cao ~0,29 m); `checks.py` bắt 6 cờ (`E2/E3/E6`), bỏ sót 2 box thừa `p17, p24`. [Báo cáo T1](../../ket-qua/prelabel_report.md) |
| T2–T3 | Rà quy tắc dừng, chuẩn bị công cụ tra cứu nhanh `local/find_pp_id.py` từ `frame + box_id` → `pp_id`. | Hỗ trợ tra nhanh `pp_id` cho cả T4 và 60 mẫu QC ở T6. |
| T4 · Vòng 1 | Đọc báo cáo script `lo6`, bàn giao cho P1; mở giúp P1 4 box trên Job `37` để xác nhận `L-Z` và kiểm `L-YAW`. | 3/3 Car (`pp_id=580, 818, 784`) đều lơ lửng → xác nhận `L-Z` (`dz = -0,44 m`); `pp_id=776` lệch 154,5°, điểm thưa. [Nhật ký audit](../../ket-qua/audit_log.csv) |
| T4 · Vòng 2 | Phụ trách `lo5` (Task `60`/Job `64` của P3, mirror Task `38`/Job `39`), soi 3 box ngẫu nhiên (`seed=XYZ`, ≤ 30 m). | Giữ `L-NONE`: `s02f33/p11` `OK`; `s01f40/p5` (`pp_id=333`) `E1` ngược 180° qua `cam01/05`; `s05f19/p27` (`pp_id=852`) `E6` box ma. |
| T4 · Vòng 3 | Xác minh bản sửa `lo4_fixed.json` (`Task 39 / Job 40`) trên 2 box Car khác Vòng 2; giữ `L-NONE` cho `lo3`. | `s02f27/p9` (`pp_id=324`) và `s04f07/p6` (`pp_id=156`) đều `OK`, đáy sát mặt đất; bác bỏ cờ `L-XY` nhầm sau scale. [Nhật ký sửa](../../ket-qua/fix_log.csv) |
| T5 | Viết phiếu lỗi `lo6` `L-Z` (`TK-4.md`), chuẩn bị danh sách `pp_id` và chia mẫu QC. | Đóng góp 1/4 ticket của nhóm với số liệu trước/sau sửa `lo6`. [TK-4](../../ket-qua/tickets/TK-4.md) |
| T6 | Tạo task bản sửa `lo6_fixed.json` (`Task 40 / Job 41`), soi đủ 10/10 box QC của `lo6`, hợp nhất 60/60 mẫu `qc.csv`, cùng P1 chốt `decision.md` & `diagnosis.json`. | `lo6` đạt **`10/10 OK`** (`0 nang`, `0 chinh`); hợp nhất đủ 60/60 dòng hợp lệ; chốt `lo1` **Hold**, `lo2`–`lo6` **Release**. [Mẫu QC](../../ket-qua/qc.csv) · [Quyết định](../../ket-qua/decision.md) |

**Cảnh báo script nhầm & box suýt giữ nguyên:**
- *Cảnh báo script nhầm:* Sau khi scale `lo4` (`1,17×`), `batch_checks.py` báo cờ `L-XY` (`Car_dxdy_centroid = [-0,145; 0,092]`). Khi soi trực quan 2 Car (`pp_id=324, 156`), tâm xe khớp hoàn toàn; độ lệch chỉ do LiDAR quét một mặt xe hướng về ego.
- *Box định giữ nhưng phải sửa:* `lo5` · `s01f40/p5` (`pp_id=333`, Car ở 3,3 m) không bị script gắn cờ và vừa khít LiDAR, nhưng đối chiếu camera `cam01/cam05` cho thấy xe chạy cùng chiều ego trong khi yaw box quay ngược ~180° (`E1`, `nang`).

**Điều tôi còn phân vân (chờ đối chiếu T7–T8):**
- Tại `lo1`, script báo `L-XY` trên Cyclist (`[0,172; -0,229]` m) nhưng chưa có lượt soi Top/Side xác nhận nên tạm chọn **Hold**. Tại `lo6`, ngoài `L-Z` đã sửa xong còn có cờ `L-YAW` Cyclist (`37%`), mới kiểm camera 1 mẫu `pp_id=776` nên chưa đủ cơ sở xoay cả lớp.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và số đo xác minh.**
   - *Lỗi một box* chỉ xảy ra cục bộ trên vài đối tượng riêng lẻ (ví dụ `lo5 s01f40/p5` bị ngược hướng `E1` hoặc `s05f19/p27` bị box ma `E6`), không tạo xu hướng lệch chung trên toàn lô.
   - *Lỗi cả lô* là sai lệch lặp lại cùng chiều trên hàng loạt box cùng một class (hoặc toàn lô) qua nhiều frame và lệch rõ so với các lô khác của cùng model. Ví dụ mã **`L-Z`** ở `lo6`: trên `n=117` box Car và `n=56` box Cyclist, trung vị `(đáy box − ground_z)` lần lượt là **`+0,518 m`** và **`+0,555 m`** (trong khi 5 lô đối chiếu chỉ quanh `+0,079 m` / `+0,116 m`), tỷ lệ cờ `E2` đạt `70,3%` (`135/192`), và soi trực quan 3 Car ở 3 frame (`pp_id=580, 818, 784`) đều thấy đáy bay lơ lửng trên view bên.

2. **Sau một phép sửa, bằng chứng nào cho phép giữ hay hoàn tác? Nêu chỉ số trước/sau và cách xác minh trên box khác.**
   - Chỉ **giữ** phép sửa khi cả chỉ số định lượng toàn lô cải thiện rõ (không làm phát sinh lỗi mới) **và** kiểm tra trực quan trên các box khác với mẫu Vòng 2 đều đạt. Nếu chỉ số xấu đi hoặc hình học trên CVAT lệch/chìm/bay, phải **hoàn tác**.
   - Ví dụ ở `lo4` (`--class Car --scale-l/w/h 1.17 --keep-base`): trước sửa trung vị Car là `3,54 × 1,49 × 1,27 m`, `0%` trong Bảng 4.3, `rate_E3 = 0,288`; sau sửa đạt `4,14 × 1,74 × 1,49 m`, `61%` trong Bảng 4.3, `rate_E3` giảm còn `0,012`. Xác minh Vòng 3 trên 2 box Car khác hẳn Vòng 2 (`s02f27/p9` `pp_id=324` và `s04f07/p6` `pp_id=156`) trên Job `40`: cả 2 đều khớp đám điểm LiDAR và giữ đáy sát mặt đất → **giữ** `lo4_fixed.json`.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Theo quy định trong `ngay-25/lab-25.md`: xem hết cả 7 box (phần thiếu bù từ lô khác cho đủ 60 mẫu), chọn quyết định **`Hold`** và giữ nguyên `Hold` đến lúc nộp.
   - Ghi rõ trường `"qc_shortfall"` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và `"root_cause"` vào **`ket-qua/diagnosis.json`**, đồng thời ghi số mẫu thực tế và lý do vào **`ket-qua/decision.md`**.
