# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

Nhóm T006 (lớp K5-L23) thực hiện bài lab kiểm định hợp nhất Camera–LiDAR theo nhánh C. Danh sách đầy đủ 5 thành viên, MSSV và phân công vai trò được ghi rõ trong [TEAM.md](../../TEAM.md).

## 2. Tóm tắt ngưỡng và kết quả kiểm định

Sau khi chạy bảng sức khỏe track cho 4 sequence đầu tiên (`ket-qua/track_health_01..04.csv`), nhóm chốt bộ ngưỡng tại `ket-qua/thresholds.yaml` và khóa lại ở mốc phút 80 bằng tag `lock-d27`. Các giá trị được đặt dựa trực tiếp trên phân bố thực tế: giữ nguyên tiêu chí lô `calib_deg: 0.5`, đặt `calib_min_frames: 3` để bỏ qua nhiễu đơn lẻ 1 frame, `moving_speed_ms: 1.0` nhằm tách hẳn cụm xe đỗ (0.0 đến 0.75 m/s) khỏi cụm xe chạy (6.77 đến 13.36 m/s), `moving_px: 6.0` để phân tách cam05 của sequence 03 khỏi mức nền dưới 4 px ở các camera sạch, `size_cv: 0.05` tách track 3 sequence 01 (0.1111) khỏi 38/41 track có biến thiên bằng 0, `yaw_jump_deg: 120` bắt lỗi lật hướng 180 độ, `v_max_car_ms: 50` bắt tráo ID (84 đến 95 m/s) và `no_support_frames: 3` lọc mất điểm tạm thời. Bên cạnh 6 luật chuẩn, nhóm viết thêm 2 luật mở rộng của nhánh B trong `scripts/fusion_checks_l2.py` là `floating` (kiểm đáy hộp lệch mặt đường quá 0.35 m) và `point_drop` (kiểm tụt điểm LiDAR dưới 30% trung vị track).

Trên 4 sequence thực hành, bộ kiểm tra báo 8 cờ và cả 8 cờ đều đúng (precision 8/8, ước lượng recall 7/7 lỗi độc lập vì tráo ID ở sequence 03 sinh 2 cờ). Sequence 02 báo 0 cờ với độ lệch 1.6 đến 3.1 px trên cả 3 camera, xác nhận là sequence sạch. Để phân biệt lỗi calibration và lỗi đồng bộ, nhóm chạy thêm `scripts/branch_c_analysis.py` kết hợp bảng xe đỗ/xe chạy, CUSUM và hồi quy tuyến tính độ lệch theo vận tốc (chi tiết nằm trong `ket-qua/check_report.md`). Quỹ mở ảnh đã sử dụng cho cả 5 sequence là 14/30 lượt, ghi đầy đủ tại `ket-qua/audit_log.csv`.

## 3. Kết quả sequence kiểm tra (sequence 05)

Sau khi gắn tag `lock-d27`, nhóm giải nén `sequence_05` và chạy `fusion_checks_l2.py` đúng một lần bằng bộ ngưỡng đã khóa, thu về 3 cờ trong `ket-qua/flags_holdout.csv` (cả 3 cờ đều xác nhận đúng, không có cờ sai). Lỗi đầu tiên là lệch calibration trên `cam01` từ frame 12 đến 19 ở mức 0.75 độ, trong đó xe đỗ lệch trung vị 13.4 px và xe chạy lệch 12.4 px; CUSUM bắt đúng điểm khởi phát tại frame 12 còn hồi quy đoạn f12–19 cho hệ số chặn 14.76 px và hệ số dốc -0.27 px/(m/s). Lỗi thứ hai là tráo ID giữa track 3 và track 8 ngay tại bước chuyển từ frame 14 sang frame 15, khiến tốc độ suy diễn nhảy lên 95 m/s và 91 m/s khi hai hộp đổi hẳn tọa độ (18.91, -6.07) và (14.28, 1.79) cho nhau. Hai camera còn lại là `cam03` và `cam05` đều sạch (2.1 đến 2.6 px).

## 4. Quyết định bàn giao và điều kiện

Nhóm áp dụng nguyên tắc cô lập lỗi ở đơn vị nhỏ nhất thay vì chặn cả lô (xem chi tiết tại `ket-qua/qc6.csv` và `ket-qua/decision.md`). Toàn bộ `sequence_02` đạt chuẩn `Release` không kèm điều kiện. Với bốn sequence còn lại, các camera sạch về cảm biến được tách riêng để cho qua phần ảnh và calib, còn các phần lỗi đều trả về `Rework` kèm điều kiện kiểm lại bằng số đo cụ thể: hiệu chỉnh lại ngoại tham số cho `cam03` của `sequence_01` (từ frame 8) và `cam01` của `sequence_05` (từ frame 12) xuống dưới 0.5 độ; đồng bộ lại timestamp cho `cam05` của `sequence_03` (frame 0–9) để hiệu xe chạy trừ xe đỗ dưới 6 px; sửa các lỗi nhãn 3D riêng lẻ gồm `size_drift` track 3 (`seq01`), `yaw_flip` track 2 và tráo ID track 4/6 (`seq03`), chiều dài phi lý track 5 và xóa box ma track 90 (`seq04`), cùng tráo ID track 3/8 (`seq05`).

## 5. Tổng hợp đóng góp và phần nâng cao

Chi tiết đóng góp thực tế và 3 câu Exit ticket của từng thành viên được lưu tại năm tệp `report/team/<MSSV>_<HoTen>.md`. Về phần mở rộng, nhóm hoàn thành đầy đủ nhánh C với 2 luật mới trong `scripts/fusion_checks_l2.py` và script phân tích độc lập `scripts/branch_c_analysis.py` phục vụ đối chiếu CUSUM và hồi quy tuyến tính; nhóm không làm thêm phần cộng điểm Xưởng tính năng CVAT. Trong quá trình làm bài, nhóm có tham khảo hỗ trợ AI để rà soát mã nguồn và đối chiếu số liệu thống kê, sau đó tự kiểm chứng lại toàn bộ bằng lệnh `labkit`, chạy lại script độc lập trên dữ liệu gốc và đối chiếu trực tiếp trên CVAT local.
