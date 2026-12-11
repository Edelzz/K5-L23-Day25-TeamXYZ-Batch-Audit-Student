# Quyết định cho 6 batch · Nhóm XYZ

Seed QC: `random.seed("XYZ")` · lệnh: `python scripts/qc_sample.py draw data --group XYZ --fixed ket-qua --out ket-qua/qc.csv` · số box: `60` (`60/60` đã soi hợp lệ).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Hold | L-XY (nghi Cyclist, chưa soi xác minh) | 0 | 8 | model | Script báo Cyclist `(0,172; −0,229)` m vs `(0,012; −0,012)` m (`n=58`); bản thử dịch làm tăng `L-Z` nên giữ gốc. QC 10 box: 8 lỗi `nang` (`7 E6`, 1 lỗi khác). Chưa soi Top/Side `L-XY` nên giữ Hold. |
| lo2 | Release | L-NONE | 0 | 5 | — | Script `L-NONE`; QC 11 box: 6 `OK`, 5 `E6` (`nang`, box ma — lỗi lẻ lặp ở nhiều lô cùng model, ghi báo cáo lỗi model). |
| lo3 | Release | L-NONE | 0 | 1 | — | Script nghi `L-YAW` (41%, `n=17`), soi 3/3 box ở Vòng 2 đều là `E4`/`E6` → bác bỏ. QC 8 box: 7 `OK`, 1 `E6` (`nang`). |
| lo4 | Release | L-SIZE (đã sửa) | 0 | 1 | — | Sửa `--class Car --scale-l/w/h 1.17 --keep-base` (`lo4_fixed.json`): `rate_E3` giảm `0,288 → 0,012`, trong Bảng 4.3 `0% → 61%`; P4 xác minh 2 box `OK`. QC 10 box: 9 `OK`, 1 `E6` (`nang`). |
| lo5 | Release | L-NONE | 0 | 4 | — | Script `L-NONE`; Vòng 2 soi 3 box: 1 `OK`, 1 `E1`, 1 `E6`. QC 11 box: 7 `OK`, 4 `E6` (`nang`, box ma bụi cây/cột/lan can — lỗi lẻ của model). |
| lo6 | Release | L-Z (đã sửa) | 0 | 0 | — | Sửa `--dz -0.44` (`lo6_fixed.json`): đáy Car − ground `+0,518 → +0,078 m`, `rate_E2` `0,703 → 0,370`. QC 10 box: **10/10 `OK`**, `0` lỗi `nang`/`chinh`. |

Luật quyết định nhóm dùng: giữ nguyên luật trong README — đánh giá trên **bản cuối** (`final_file`), chỉ chọn `Rework` nếu còn lỗi cả lô `L-*` sau khi sửa; lỗi `E6` (box ma) xuất hiện trên mọi lô cùng model là lỗi của model (ghi báo cáo & ticket), không kết luận lô hỏng; chọn `Hold` cho `lo1` vì cờ `L-XY` trên Cyclist chưa được soi trực quan để xác nhận hay bác bỏ.
