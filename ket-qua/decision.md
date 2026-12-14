# Quyết định bàn giao · Day 27

Dưới đây là quyết định kiểm định của nhóm T006 theo đơn vị nhỏ nhất có thể (tách riêng phần cảm biến theo từng camera/đoạn frame và phần nhãn 3D theo từng track/đoạn frame) nhằm tránh giữ lại toàn bộ lô một cách không cần thiết.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Mã gốc | Con số làm bằng chứng | Điều kiện mở lại / bàn giao |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | cam01, cam05 (cảm biến) | Release | — | Độ lệch trung vị xe đỗ/chạy 2.0–2.4 px (< 9 px), CUSUM không kích hoạt | Đạt tiêu chí cảm biến, cho qua phần ảnh và calib |
| sequence_01 | cam03, frame 8–19 | Rework | SNS | Lệch 1.10 deg (> 0.5 deg); xe đỗ 18.8 px, xe chạy 20.2 px; CUSUM bắt frame 8; hồi quy a=20.70 px, b=-0.10 | Hiệu chỉnh lại ngoại tham số cam03 từ frame 8–19 đến khi độ lệch trung vị < 0.5 deg (~9 px) rồi chạy lại `calib_step` |
| sequence_01 | track 3, frame 10–19 | Rework | LBL | Chiều dài nhảy từ 4.35 m lên 5.44 m (+25%), `size_cv = 0.1111` | Chỉnh kích thước cuboid track 3 frame 10–19 về ổn định quanh 4.35 m (`size_cv <= 0.05`) |
| sequence_02 | Cả 3 camera và toàn bộ 10 track | Release | — | 0 cờ trên cả 8 luật; độ lệch trung vị 1.6–3.1 px; hiệu `mv - st <= 1.5 px`; `size_cv = 0.0` | Không có điều kiện kèm theo, đủ chuẩn bàn giao |
| sequence_03 | cam01, cam03 (cảm biến) | Release | — | Độ lệch trung vị 1.7–2.2 px (< 9 px), hồi quy |b| <= 0.04 | Đạt tiêu chí cảm biến |
| sequence_03 | cam05, frame 0–9 | Rework | SNS / PRC | Xe đỗ khớp 2.1 px, xe chạy lệch 10.0–15.5 px (`mv - st = 9.7 px`); hồi quy f0–9 có a=0.54 px, b=+2.17 px/(m/s) | Kiểm tra pipeline ghi nhận thời gian và đồng bộ lại timestamp cam05 frame 0–9 đến khi hiệu `mv - st < 6.0 px` |
| sequence_03 | track 2, frame 6–9 | Rework | LBL | Góc yaw lật ngược 180.0 deg (từ -180 deg sang 0 deg rồi quay lại ở frame 10) | Xoay lại hướng yaw track 2 ở frame 6–9 về đúng chiều xe (-180 deg) |
| sequence_03 | track 4 và track 6, frame 12–19 | Rework | LBL | Tốc độ suy diễn 84 m/s tại frame 11–12; hai track đổi hẳn tọa độ (x=23.03 m và 31.54 m) | Gán lại đúng track ID ban đầu cho hai xe từ frame 12–19 để `implied_speed < 50 m/s` |
| sequence_04 | Cả 3 camera (cảm biến) | Release | — | Độ lệch trung vị 1.8–3.1 px (< 9 px), không có dấu hiệu calib hay đồng bộ | Đạt tiêu chí cảm biến |
| sequence_04 | track 5, frame 0–19 | Rework | LBL | Chiều dài `l = 9.50 m` vượt dải hợp lý của lớp Car (`3.0–6.0 m`), độ lệch chiếu 8.5 px | Kiểm tra lại phân lớp (nếu là xe tải/buýt thì đổi class; nếu là Car thì cắt gọn cuboid về 3.0–6.0 m) |
| sequence_04 | track 90, frame 4–11 | Rework | LBL / MDL | 0 điểm LiDAR trong hộp suốt 8 frame liên tiếp tại (22.0, -9.0) | Xóa bỏ box ma track 90 (và rà lại bộ lọc tiền gán nhãn để không sinh box khi số điểm LiDAR < 10) |
| sequence_05 | cam03, cam05 (cảm biến) | Release | — | Độ lệch trung vị 2.1–2.6 px (< 9 px), CUSUM không kích hoạt | Đạt tiêu chí cảm biến |
| sequence_05 | cam01, frame 12–19 | Rework | SNS | Lệch 0.75 deg (> 0.5 deg); xe đỗ 13.4 px, xe chạy 12.4 px; CUSUM bắt frame 12; hồi quy f12–19 có a=14.76 px, b=-0.27 | Hiệu chỉnh lại ngoại tham số cam01 từ frame 12–19 đến khi độ lệch trung vị < 0.5 deg (~9 px) rồi kiểm lại |
| sequence_05 | track 3 và track 8, frame 15–19 | Rework | LBL | Tốc độ suy diễn 95 m/s (track 3) và 91 m/s (track 8) tại frame 14–15 do tráo vị trí (18.91, -6.07) và (14.28, 1.79) | Khôi phục đúng track ID gốc của hai xe từ frame 15–19 đến khi không còn cờ `implied_speed` |

Mã nguyên nhân áp dụng theo quy định: `LBL` (lỗi người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn), `SNS` (cảm biến/calibration; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình xử lý dữ liệu). Tất cả 5 sequence đều đã được kiểm định đầy đủ bằng cả số liệu lẫn nhật ký xác nhận nên không có mục nào ở trạng thái chưa kiểm (Hold).
