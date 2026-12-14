# Báo cáo cá nhân — Phạm Lâm Anh (2A202603029)

## 1. Thông tin thành viên

Họ tên: Phạm Lâm Anh
MSSV: 2A202603029
Email: lamanhpham0@gmail.com
Bí danh và vai trò trong nhóm: P1, Trưởng guideline (phụ trách đọc phân bố dữ liệu và chốt ngưỡng trong `thresholds.yaml`).

## 2. Phần việc phụ trách và đóng góp cụ thể

Phần việc chính của tôi trong buổi lab là ngồi đọc bốn bảng `track_health_01.csv` đến `track_health_04.csv` trước khi cả nhóm động tới CVAT. Tôi đề xuất giữ `calib_deg` ở mức 0.5 độ theo tiêu chí lô và đặt `size_cv` bằng 0.05 vì khi nhìn toàn bộ 41 track thì có tới 38 track biến thiên bằng 0, hai track ở sequence 03 chỉ nhích lên 0.021, còn riêng track 3 ở sequence 01 vọt lên 0.1111. Tương tự, `moving_speed_ms` đặt ở 1.0 m/s vì dữ liệu tách hai nhóm khá gọn: xe đỗ chạy từ 0 đến 0.75 m/s còn xe chạy từ 6.77 đến 13.36 m/s. Sau đó khi nhóm quyết định làm nhánh C, tôi bổ sung thêm ngưỡng cho hai luật mới là `float_tol_m: 0.35` và `point_drop_ratio: 0.30` dựa trên việc các box sạch chỉ lệch đáy tối đa 0.10 m và tỷ lệ điểm thấp nhất là 0.66.

Cờ tôi trực tiếp theo dõi kỹ nhất là `size_drift` của track 3 trên `sequence_01` từ frame 10 đến 19. Trên dữ liệu và khi đối chiếu lại ở frame 10, chiều dài hộp nhảy từ 4.35 m ở 9 frame đầu lên 5.44 m rồi giữ nguyên tới cuối đoạn, tức tăng đúng 25% nên đây là cờ báo đúng thuộc lỗi gán nhãn (`LBL`).

Có một lần tôi phải đổi ý khi xem `sequence_02`. Ban đầu thấy sequence này không nổ cờ nào, tôi sợ mình đặt `moving_px: 6.0` và `calib_min_frames: 3` hơi lỏng tay. Nhưng khi bóc số liệu từng frame ra xem thì hóa ra độ lệch trung vị cả ba camera chỉ quanh 1.6 đến 3.1 px, riêng frame 1 trên cam03 và cam05 có nhích lên khoảng 5.6 px rồi hết ngay. Nếu hạ ngưỡng xuống thấp hơn thì lại báo nhầm trên sequence sạch, nên tôi giữ nguyên bộ ngưỡng và ghi rõ lý do vào báo cáo.

Với tôi, dấu hiệu đáng tin nhất để tách calibration khỏi đồng bộ là nhìn độ dốc hồi quy theo tốc độ kết hợp với chênh lệch xe đỗ và xe chạy. Calibration làm mọi xe lệch gần như nhau nên hệ số chặn lớn (20.70 px ở `cam03` sequence 01) còn độ dốc gần bằng 0; ngược lại đồng bộ làm xe đỗ vẫn khớp (2.1 px) nhưng xe chạy lệch tăng mạnh theo vận tốc với độ dốc dương rõ rệt (+2.17 px/(m/s) ở `cam05` sequence 03).

## 3. Bằng chứng

Tôi phụ trách biên soạn phần ngưỡng và lý do trong `ket-qua/thresholds.yaml`, đối chiếu phân bố ở `ket-qua/track_health_01..04.csv` và kiểm tra tính nhất quán của phần giải thích sequence sạch trong `ket-qua/check_report.md`.

## 4. Exit ticket

Câu 1: Nếu xe đỗ vẫn khớp ảnh mà chỉ xe chạy bị lệch khoảng 10 px thì khả năng rất cao là lỗi lệch đồng bộ thời gian giữa camera và LiDAR (hoặc nhãn 3D), vì xe đứng yên không đổi vị trí theo thời gian còn xe chạy đã kịp đi thêm một đoạn. Mã nguyên nhân gốc là `SNS` (hoặc `PRC` nếu xuất phát từ bước ghép timestamp trong quy trình xử lý).

Câu 2: Phải khóa ngưỡng trước khi chạy `sequence_05` để giữ tính khách quan cho tập kiểm tra holdout. Nếu nhìn kết quả trên sequence 05 rồi mới quay lại chỉnh ngưỡng cho vừa khít thì bộ kiểm tra bị overfitting vào dữ liệu kiểm thử, không còn phản ánh đúng năng lực bắt lỗi thật khi đem ra chạy trên các lô dữ liệu mới.

Câu 3: Khi `implied_speed` báo 80 m/s ở một xe con, hai nguyên nhân phổ biến là hai xe bị tráo track ID cho nhau giữa hai frame liền kề, hoặc người gán nhãn kéo nhầm tâm cuboid nhảy vọt sang vị trí khác (nhãn lỗi/nhiễu nặng). Chỉ cần tốn một lượt mở ảnh ở đúng frame xảy ra bước nhảy để nhìn xem vị trí mới của track đó có đang trùng đúng lên một chiếc xe khác hay không: nếu hai hộp đổi chỗ cho nhau thì là tráo ID, còn nếu hộp nhảy vào khoảng trống không có xe thì là vẽ lệch vị trí.
