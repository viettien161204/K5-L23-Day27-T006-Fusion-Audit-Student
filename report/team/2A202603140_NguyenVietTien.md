# Báo cáo cá nhân — Nguyễn Viết Tiến (2A202603140)

## 1. Thông tin thành viên

Họ tên: Nguyễn Viết Tiến
MSSV: 2A202603140
Email: nguyenviettien161204@gmail.com
Bí danh và vai trò trong nhóm: P2, Người chạy lệnh và thao tác chính trên máy (chạy `labkit`, `fusion_checks_l2.py`, đóng gói và đẩy dữ liệu lên CVAT local).

## 2. Phần việc phụ trách và đóng góp cụ thể

Trong buổi hôm nay tôi đảm nhận gần như toàn bộ phần dựng môi trường, giải nén dữ liệu, đóng gói 5 file zip ra ngoài thư mục `../d27-cvat/` và đẩy đủ 5 sequence lên CVAT local (task 78 đến 82) để cả nhóm có thể soi trực tiếp. Ở phần ngưỡng, tôi cùng P1 rà lại `no_support_frames: 3` với `min_points: 10` và `v_max_car_ms: 50` vì lúc chạy thử trên 4 sequence đầu thấy tốc độ xe thật cao nhất mới hơn 13 m/s, còn hộp ma thì trống trơn tới 8 frame liên tiếp. Đến mốc phút 80, tôi chạy kiểm tra `labkit`, tự tay commit, gắn tag `lock-d27` rồi mới chạy duy nhất một lần trên `sequence_05` để ra `flags_holdout.csv`.

Trên CVAT, tôi là người trực tiếp soi `sequence_04` và bắt ra hai lỗi rất rõ: track 5 từ frame 0 đến 19 có chiều dài tới 9.50 m, quá dài so với một chiếc xe con thông thường (lỗi `size_plausible`, mã `LBL`), và track 90 từ frame 4 đến 11 nằm ở tọa độ (22.0, -9.0) nhưng bên trong hoàn toàn không có điểm LiDAR nào (0 điểm), đúng là box ma (`no_support`, mã `LBL`/`MDL`). Sau đó tôi cũng đối chiếu thêm các cờ ở `sequence_01`, `sequence_03` và `sequence_05` mà script báo ra.

Lần tôi phải thay đổi suy nghĩ đáng nhớ nhất là sau khi tự soi mắt thường trên CVAT. Lúc đầu tôi nhìn thấy ở `sequence_03` từ frame 13 trở đi track 10 đi ra khỏi vùng phía trước, và ở `sequence_01`, `sequence_02`, `sequence_04` có một số cặp xe chạy (như track 8 và 10 hay 7 và 9) có hộp hơi chồng vào nhau nên tôi tưởng đó là lỗi gán nhãn. Nhưng khi kiểm tra lại tọa độ và mật độ điểm LiDAR bằng script thì track 10 thực chất chỉ chạy vượt ra phía sau xe thu dữ liệu (`x` từ -1.1 m đến -8.8 m) và vẫn còn 366 đến 383 điểm LiDAR trong hộp; còn `sequence_02` là sequence sạch với 0 cờ vi phạm. Từ đó tôi rút ra là soi mắt thường rất dễ bị đánh lừa nếu không kiểm chéo lại bằng số liệu.

Theo trải nghiệm chạy script hôm nay, cách chắc ăn nhất để phân biệt calibration và đồng bộ là kiểm tra cả xe đứng yên lẫn xe đang chạy trên cùng một camera và cùng một đoạn frame. Ở `cam03` sequence 01 (frame 8–19) và `cam01` sequence 05 (frame 12–19), cả hai nhóm xe đều lệch đều khoảng 13 đến 20 px nên chắc chắn là lệch góc gắn camera. Còn ở `cam05` sequence 03 (frame 0–9), xe đỗ vẫn khớp quanh 2 px trong khi xe chạy lệch vọt lên hơn 10 px, rõ ràng là lệch thời gian.

## 3. Bằng chứng

Tôi trực tiếp chạy và giữ tên tệp cho `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv`, cập nhật cột `checked`/`correct`, chạy `scripts/branch_c_analysis.py` và thực hiện toàn bộ thao tác Git cùng tag `lock-d27`.

## 4. Exit ticket

Câu 1: Xe đỗ khớp ảnh mà xe chạy lệch 10 px là dấu hiệu điển hình của lỗi lệch đồng bộ thời gian giữa ảnh camera và điểm LiDAR/cuboid. Nguyên nhân gốc có thể ghi `SNS` (đồng bộ phần cứng cảm biến) hoặc `PRC` (lỗi ghép timestamp ở khâu xử lý dữ liệu).

Câu 2: Khóa ngưỡng trước khi mở `sequence_05` giống như tách riêng tập test trong học máy. Nếu được sửa ngưỡng sau khi đã xem `sequence_05` thì kết quả đánh giá không còn trung thực, rất dễ giấu đi việc bộ ngưỡng của mình yếu trên dữ liệu chưa từng thấy.

Câu 3: Một chiếc xe con không thể chạy 80 m/s (gần 290 km/h) trong cảnh đường phố bình thường, nên thường chỉ có hai khả năng: một là gán nhầm/tráo track ID giữa hai xe khác nhau ở frame liên tiếp, hai là lỗi hộp nhảy vị trí đột ngột do người gán nhãn hoặc bộ theo dõi bị lạc. Ta chỉ cần mở ảnh đúng tại frame chuyển tiếp của track đó: thấy hai xe đổi nhãn cho nhau (như track 4 và 6 ở `seq03` hay track 3 và 8 ở `seq05`) thì chốt là tráo ID, còn nếu hộp bật sang chỗ khác không khớp xe nào thì là lỗi vị trí.
