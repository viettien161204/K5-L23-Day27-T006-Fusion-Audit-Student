# Bảng đúng/sai của bộ kiểm tra · Day 27 (Nhánh C)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | cam03 frame 8–19, lệch 1.10 deg (xe đỗ track 4 lệch 19.0 px, xe chạy track 7 lệch 23.6 px) → `SNS` |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | cam05 frame 0–9, `moving - static = 9.7 px` (xe đỗ track 5 lệch 0.8 px, xe chạy track 7 lệch 18.4 px) → `SNS`/`PRC` |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | track 5 frame 0–19, `l=9.50 m` vượt dải Car `[3.0, 6.0]` m → `LBL` |
| size_drift | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | track 3 frame 10–19, `l` tăng từ 4.35 m lên 5.44 m (+25%, `size_cv=0.1111`) → `LBL` |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | track 2 frame 6–9, yaw lật 180.0 deg (`-180°` → `0°` → `-180°`) → `LBL` |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | track 4 & track 6 frame 11–12, tốc độ 84 m/s do tráo ID (`x=23.03 m` ↔ `31.54 m`) → `LBL` |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | track 90 frame 4–11, 0 điểm LiDAR bên trong → `LBL`/`MDL` |
| floating *(Nhánh B)* | sequence_01..04 | 0 | 0 | 0 | 0 | 0/0 | Luật mới kiểm đáy cuboid `|z_bot - (-1.8)| > 0.35 m` ≥ 2 frame; không có cờ sai trên seq 01–04 |
| point_drop *(Nhánh B)* | sequence_01..04 | 0 | 0 | 0 | 0 | 0/0 | Luật mới kiểm tụt điểm LiDAR `< 30%` trung vị track ≥ 2 frame; không có cờ sai trên seq 01–04 |

Tổng cộng: **8/8 cờ đúng** (xác nhận 100% cờ báo của mọi luật; đã dùng **10/30 lượt** mở ảnh trong `audit_log.csv`, còn 20 lượt dự phòng cho `sequence_05`).

**Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó:**
- `sequence_02` báo **0 cờ** trên cả 8 luật. Độ lệch trung vị của cả 3 camera đều thấp (`1.6–3.1 px`), dưới tiêu chí `0.5° ≈ 9 px` và hiệu `moving - static ≤ 1.5 px`. Không phải do ngưỡng quá lỏng: giữ `calib_min_frames: 3` và `moving_px: 6.0` giúp tránh báo nhầm nhiễu đơn lẻ 1 frame (ví dụ frame 1 trên `cam03`/`cam05` có xe chạy lệch ~5.6–5.7 px) trong khi vẫn bắt trọn mọi lỗi thật ở `sequence_01`, `sequence_03`, `sequence_04`.
- *Ghi chú đối chiếu trực quan CVAT:* Trong dữ liệu mô phỏng có hiện tượng 2 xe chạy ở làn gần nhau chạm/chồng box (`seq01` track 8 & 10 f11–19; `seq02` track 7 & 9 f0–17; `seq04` track 8 & 10 f0–19) và `seq03` track 10 đi qua phía sau xe ego từ f13 (`x = -1.1..-8.8 m`, vẫn có 366–383 điểm LiDAR). Nhóm đã kiểm tra lại và xác nhận đây không phải lỗi cảm biến/nhãn theo tiêu chí lô.

---

## Phân tích Nhánh B & C · Xe đỗ / xe chạy, CUSUM và Hồi quy theo tốc độ

Chạy lại kết quả bằng:
`python scripts/branch_c_analysis.py --seqs data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04`

| Sequence | Camera | Xe đỗ trung vị (px) | Xe chạy trung vị (px) | Hiệu `mv - st` (px) | CUSUM frame bắt đầu (`μ0=2.5, k=2.5, h=15`) | Hồi quy `a` chặn (px) | Hồi quy `b` dốc `px/(m/s)` | Hệ số `r` | Chẩn đoán |
| --- | --- | ---: | ---: | ---: | :---: | ---: | ---: | ---: | --- |
| sequence_01 | cam01 | 2.4 | 2.0 | -0.4 | — | 2.82 | -0.00 | -0.01 | Sạch |
| **sequence_01** | **cam03** | **15.8** *(f8–19: 18.8)* | **13.3** *(f8–19: 20.2)* | **-2.6** | **Frame 8** | **13.21** *(f8–19: 20.70)* | **-0.13** *(f8–19: -0.10)* | **-0.07** | **Calibration (`SNS`)** |
| sequence_01 | cam05 | 2.4 | 2.2 | -0.3 | — | 2.71 | +0.00 | +0.01 | Sạch |
| sequence_02 | cam01 | 1.7 | 2.3 | +0.6 | — | 2.10 | +0.06 | +0.18 | Sạch |
| sequence_02 | cam03 | 1.6 | 3.1 | +1.5 | — | 2.06 | +0.11 | +0.25 | Sạch |
| sequence_02 | cam05 | 2.1 | 2.5 | +0.4 | — | 2.50 | +0.03 | +0.10 | Sạch |
| sequence_03 | cam01 | 2.2 | 1.7 | -0.5 | — | 2.81 | -0.04 | -0.09 | Sạch |
| sequence_03 | cam03 | 2.1 | 2.2 | +0.2 | — | 2.16 | +0.04 | +0.14 | Sạch |
| **sequence_03** | **cam05** | **2.1** | **9.6** *(f0–9: 10–15.5)* | **+7.5** | — | **1.28** *(f0–9: 0.54)* | **+1.98** *(f0–9: +2.17)* | **+0.49** | **Đồng bộ (`SNS`/`PRC`)** |
| sequence_04 | cam01 | 2.6 | 2.1 | -0.5 | — | 4.10 | -0.08 | -0.13 | Sạch |
| sequence_04 | cam03 | 1.8 | 2.9 | +1.1 | — | 2.34 | +0.09 | +0.19 | Sạch |
| sequence_04 | cam05 | 3.1 | 2.3 | -0.8 | — | 4.03 | -0.12 | -0.27 | Sạch |

**Phân biệt đồng bộ và calibration:**
- **Lỗi Calibration (`SNS`):** xe đỗ track `4` lệch **19.0 px** (trung vị f8–19: **18.8 px**), xe chạy track `7` lệch **23.6 px** (trung vị f8–19: **20.2 px**) trên `cam03` `sequence_01` frame `8–19`. CUSUM ước lượng chính xác điểm khởi phát **frame 8**; hồi quy f8–19 cho hệ số chặn lớn **`a = 20.70 px`** và độ dốc **`b = -0.10 px/(m/s) ≈ 0`** → lệch không phụ thuộc tốc độ.
- **Lỗi Đồng bộ thời gian (`SNS`/`PRC`):** xe đỗ track `5` lệch **0.8 px** (trung vị **2.1 px**), xe chạy track `7` lệch **18.4 px** (trung vị f0–9: **10.0–15.5 px**, hiệu `moving - static = 9.7 px`) trên `cam05` `sequence_03` frame `0–9`. Hồi quy cho hệ số chặn gần 0 (**`a = 1.28 px`**, f0–9 là **`0.54 px`**) và hệ số dốc dương mạnh (**`b = +1.98 px/(m/s)`**, f0–9 là **`+2.17 px/(m/s)`**, `r = +0.49`) → lệch tăng tuyến tính theo vận tốc.

**Nhánh C · Recall có mẫu số:** `recall = 7 / 7` lỗi độc lập (tương ứng `8 / 8` cờ xác nhận, do lỗi tráo ID ở `sequence_03` tạo 2 cờ trên track 4 và track 6; mẫu số = 7 lỗi thật nhóm đã xác nhận trên `sequence_01..04`: `calib_step`, `size_drift`, `moving_only`, `yaw_flip`, `ID swap`, `size_plausible`, `no_support`; đây là ước lượng trên phần dữ liệu đã kiểm, không có nhãn chuẩn tuyệt đối).
