# Báo cáo cá nhân · Day 25 · Batch Audit

- **Họ và tên:** Nguyễn Hữu Lộc
- **MSSV:** `2A202603313`
- **Nhóm:** XYZ · **Lớp:** L2-L3 · **Mã vai:** `P3`

---

## 1. Phần việc đã thực hiện (P3)

1. **Chuẩn bị & nhận lô:** Cài đặt môi trường `.venv`, giải mã `d25-lots.enc` vào `data/` (đủ 6 lô), tạo task CVAT gốc `D25-XYZ-lo5` (Task `60` / Job `64`, 6 frame, 182 cuboid) và bàn giao cho P4. Khởi tạo thư mục `ket-qua/tickets/`, `local/` và các mẫu nhật ký `audit_log.csv`, `fix_log.csv`.
2. **T2 · Ngân sách 40 lượt:** Chốt phương án phân bổ ngân sách 40 lượt soi (`lo1`–`lo4`: 7 lượt/lô, `lo5`–`lo6`: 6 lượt/lô; Vòng 2: 24, Vòng 3: 12, Dự phòng: 4; `T1 = 0` vì T1 làm trên frame Day 24) đưa vào `ket-qua/audit_plan.md`.
3. **T3 · Bảng chứng cứ & thống kê khoảng cách:** Tổng hợp 516 dòng cờ từ `ket-qua/flags.csv` kèm bảng đếm `lô × class × khoảng cách` (`< 15 m`, `15–30 m`, `30–50 m`) phục vụ T4 và T5.
4. **T4 · Ba vòng kiểm định & hợp nhất nhật ký:**
   - **Vòng 1 (`lo5`):** Đọc `batch_report.json` (kết luận `L-NONE`, Car `đáy − ground_z = +0,143 m`, Cyclist `+0,026 m`, Pedestrian `+0,494 m` nhưng `n = 10 < 20`), chọn 3 box ngẫu nhiên (seed `XYZ`, ≤ 30 m, 3 frame khác nhau: `s01f40/p5`, `s02f33/p11`, `s05f19/p27`) bàn giao cho P4.
   - **Vòng 2 (`lo3`, `lo4`):** Soi trực quan 7 box trên CVAT:
     - `lo3` (3/4 lượt, dừng sớm tiết kiệm 1 lượt): `s01f33/p23` (`pp_id=802`, `E4` xe đạp không người), `s03f45/p3` (`pp_id=957`, `E4` không phải Cyclist), `s03f45/p29` (`pp_id=418`, `E6` box ma đặt vào cái cây) → **bác bỏ cờ `L-YAW`, giữ `L-NONE`**.
     - `lo4` (4/4 lượt): `s03f52/p13` (`pp_id=499`, `E6` dải phân cách), `s02f06/p26` (`pp_id=255`, `E4` không phải Car), `s03f52/p15` (`pp_id=31`, `E3` Car nhỏ hơn đám điểm), `s04f27/p10` (`pp_id=626`, `score=0,954`, `E3` Car nhỏ hơn đám điểm) → **xác nhận `L-SIZE` cho Car trên 2 frame khác nhau**, chạy thử `fix_lot.py --class Car --scale-l/w/h 1.17 --keep-base` (135 box) và bàn giao cho P2/P4 xác minh Vòng 3.
   - **Hợp nhất nhật ký:** Gộp `ket-qua/audit_log.csv` (17/40 lượt đã dùng, còn 23 lượt, đạt `scripts/audit_report.py` và `labkit --checkpoint audit`).
5. **T5 · Báo cáo lỗi model & phiếu lỗi:** Hoàn thiện `ket-qua/model_defect_report.md` (đủ bảng `batch × class × khoảng cách`, nguyên nhân gốc, đối chiếu 3 điểm yếu có số của Day 24) và viết `ket-qua/tickets/TK-1.md` (`lo6` L-Z), `ket-qua/tickets/TK-3.md` (`lo3`/`lo4`/`lo5` box ma `E6` & sai class `E4` gây báo nhầm `L-YAW`), rà soát ghép đủ bộ 4 phiếu `TK-1`–`TK-4`.
6. **T6 · QC `lo5`:** Chấm đủ **11/11 box QC** của `lo5` (seed `XYZ`, `lot_sha256=2f078c94...`) trên camera + LiDAR BEV/Side: **7/11 `OK`**, **4/11 `E6` (`nang`)** (box ma trên cột đèn, lan can trống, bụi cây: `pp_id=917, 235, 801, 405`), không có lỗi lặp cả lô → ủng hộ **Release `lo5`**.

---

## 2. Phiếu cá nhân (ghi trước T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label giúp giảm 16,2% công so với vẽ mới (10,9 vs 13,0) nhưng còn nhiều box thừa (22 box xóa so với v1) và lỗi E2/E1 | `s03f23`: `p2` đáy thấp −0,49 m, `p4` ngược đầu 180° nhưng script Day 24 bỏ sót | Cần kiểm tra bằng camera cho lỗi hướng (E1), không chỉ dựa vào LiDAR |
| Lô của tôi ở vòng 1 (`lo5`) | `L-NONE` (không lỗi cả lô) | Car đáy − mặt đất `+0,143 m`, Cyclist `+0,026 m`, size/XY/yaw đều trong ngưỡng; Pedestrian `+0,494 m` nhưng `n = 10 < 20` | Giao 3 box ngẫu nhiên (`pp_id=333, 186, 852`) cho P4 soi kiểm bỏ sót |
| Lô của tôi ở vòng 2 (`lo3`, `lo4`) | `lo3`: `L-NONE` (cờ `L-YAW` là báo nhầm); `lo4`: xác nhận `L-SIZE` cho Car | `lo3`: 3/3 Cyclist bị cờ (`pp_id=802, 957, 418`) là xe đạp không người và cái cây; `lo4`: 2/2 Car thật trên 2 frame (`pp_id=31, 626`) nhỏ đều ~15% so với đám điểm | Không sửa `lo3`; sửa `lo4` Car `--scale 1.17 --keep-base` rồi bàn giao P4 xác minh Vòng 3 |
| Lô của tôi ở vòng 3 / T6 QC (`lo5`) | `lo5` sạch ở mức lô, chỉ có lỗi lẻ box ma trên vật tĩnh ven đường | 11 box QC `lo5`: 7/11 `OK` (xe thật đúng hướng, sát đất), 4/11 `E6` (`pp_id=917, 235, 801, 405`) đặt vào bụi cây/cột/lan can | Ghi lỗi box ma vào `TK-3.md` và `model_defect_report.md`, đề xuất Release `lo5` |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `L-YAW` ở `lo3` (`Cyclist_yaw_rev = 0,41`, 17 cặp) | Mở camera 3/3 box bị cờ (`pp_id=802, 957, 418`) đều không phải Cyclist đang lưu thông (cái cây, xe đạp dựng không người) | Dừng sớm ở 3 box, không xoay yaw `lo3`, đưa vào Slide 3 & `TK-3.md` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Nhóm Car `lo4` (`pp_id=31`, `pp_id=626`) — ban đầu thấy 2 box đầu (`499`, `255`) là box ma/sai class nên tưởng `lo4` nhiễu lẻ | Khi mở thêm box Car `score = 0,954` (`s04f27/p10`, `pp_id=626`) thì vẫn bị nhỏ đều ~15% giống `s03f52/p15` (`pp_id=31`), khớp `Car_in_table = 0%` | Giữ quyết định sửa cả lớp Car `lo4` bằng `--scale 1.17 --keep-base` |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Ban đầu thấy script báo cờ `L-YAW` ở `lo3` (41% > gấp đôi trung vị 20% của 5 lô còn lại) nên nghi `lo3` bị ngược hướng cả lớp Cyclist; nhưng sau khi mở camera soi 3 box thực tế (`pp_id=802, 957, 418`), tôi đổi sang bác bỏ `L-YAW` và giữ nguyên `lo3` (tiết kiệm lượt và tránh làm hỏng cả lô). *(Sẽ cập nhật thêm sau khi Coach công bố đáp án ở T7 nếu có điểm bỏ sót.)*

---

## 3. Exit ticket

### Câu 1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
- **Lỗi một box (lỗi lẻ, `E1`–`E8`)** chỉ xảy ra cục bộ trên từng đối tượng riêng lẻ (ví dụ một box ma đặt vào cái cây như `lo3 s03f45/p29 pp_id=418` hay một xe bị ngược đầu đơn lẻ như `lo5 s01f40/p5 pp_id=333`), không lặp theo cùng hướng/cùng biên độ trên cả một class và không sửa được bằng một phép biến đổi chung. Ngược lại, **lỗi cả lô (`L-*`)** là sai lệch hệ thống lặp đồng loạt cùng chiều trên đa số box của một class (hoặc cả lô), lệch rõ so với mốc vật lý/Bảng 4.3 **và** so với các lô còn lại của cùng model, nên có thể sửa đồng loạt bằng một phép dịch, xoay hoặc co giãn.
- **Ví dụ kiểm chứng (`L-SIZE` ở `lo4`):** Trong `ket-qua/batch_report.json` (`batch_rule_size`), toàn bộ **135 box Car** trong 50 m của `lo4` có trung vị kích thước **`3,54 × 1,49 × 1,27 m`** với **`0%` nằm trong Bảng 4.3** (`rate_E3 = 0,288`), thấp hơn hẳn trung vị `57%` của 5 lô còn lại (`4,04 × 1,74 × 1,50 m`, tỉ số chênh đều 3 chiều `1,14 / 1,17 / 1,17`), trong khi `Cyclist` cùng lô đạt `97%` trong bảng. Người khác có thể chạy lại `python src/batch_checks.py data` và mở 2 box Car trên 2 frame khác nhau (`s03f52/p15 pp_id=31` và `s04f27/p10 pp_id=626`) trên CVAT để xác nhận hộp nhỏ hơn cụm điểm LiDAR thật ~15%.

### Câu 2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
- **Tiêu chí giữ hay hoàn tác:** Chỉ **giữ** phép sửa khi thỏa đồng thời 2 điều kiện: (1) chỉ số tổng hợp trên cùng phạm vi đo (`batch_report_sau_sua.json`) cải thiện rõ về mức các lô cùng model, hết cờ lỗi mục tiêu và không sinh lỗi hình học thật mới; và (2) người khác mở trực quan trên CVAT **ít nhất 2 box mới khác hoàn toàn mẫu Vòng 2** xác nhận hộp khớp điểm LiDAR/mặt đường tốt hơn. Nếu chỉ số đo hoặc hình học trực quan xấu đi, phải **hoàn tác** ngay và đưa tệp thử ra khỏi `ket-qua/`.
- **Chỉ số trước/sau & xác minh trên `lo4` (`--class Car --scale-l/w/h 1.17 --keep-base`, 135 box):**
  - *Trước sửa:* `Car l/w/h = 3,54 × 1,49 × 1,27 m`, tỉ lệ trong Bảng 4.3 = **`0%`**, `rate_E3 = 0,288`, có cờ `L-SIZE`.
  - *Sau sửa:* `Car l/w/h = 4,14 × 1,74 × 1,49 m`, tỉ lệ trong Bảng 4.3 = **`61%`**, `rate_E3 = 0,012`, **hết cờ `L-SIZE`**, độ cao đáy giữ nguyên `+0,09 m` nhờ `--keep-base`.
  - *Xác minh trên box khác:* P4 (Vòng 3) mở **2 box Car khác Vòng 2** trên bản đã sửa (`lo4_fixed.json`, Task 39 / Job 40) là `s02f27/p9` (`pp_id=324`, 11,7 m) và `s04f07/p6` (`pp_id=156`, 5,0 m) — cả 2 đều khớp khít đám điểm nóc/cản xe, đáy sát mặt đường, không lệch XY → đủ bằng chứng **giữ** `ket-qua/lo4_fixed.json`.

### Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
- Vì yêu cầu tối thiểu của QC là **≥ 8 box hợp lệ mỗi lô** trong bán kính 50 m, khi một lô sau sửa chỉ còn 7 box đủ điều kiện, lệnh `qc_sample.py draw` sẽ rút hết cả 7 box của lô đó và tự bù từ lô khác cho đủ 60 box.
- Nhóm phải **soi hết cả 7 box đó**, chọn quyết định **`Hold`** (giữ `Hold` đến tận lúc nộp `submit-d25`, không đổi sang Release), điền **`root_cause`** hợp lệ (`nhãn` / `model` / `cảm biến` / `quy trình`), ghi trường **`qc_shortfall`** trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và ghi rõ số lượng thực tế cùng lý do vào **`ket-qua/decision.md`**.
