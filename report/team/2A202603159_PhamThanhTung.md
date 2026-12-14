# Báo cáo cá nhân — Phạm Thanh Tùng (2A202603159)

## 1. Thông tin thành viên

Họ tên: Phạm Thanh Tùng
MSSV: 2A202603159
Email: tungpham1824@gmail.com
Bí danh và vai trò trong nhóm: P3, Trưởng nhật ký (kiểm soát quỹ 30 lượt mở ảnh và ghi nhận `ket-qua/audit_log.csv`).

## 2. Phần việc phụ trách và đóng góp cụ thể

Nhiệm vụ của tôi là giữ kỷ luật cho ngân sách 30 lượt mở ảnh của cả nhóm sao cho không vượt quá 3 lượt mỗi track và 10 lượt mỗi sequence, đồng thời đảm bảo mỗi dòng ghi vào `audit_log.csv` đều có đủ lý do mở ảnh trước khi xem và kết luận cụ thể sau khi xem. Về phần ngưỡng, tôi góp ý giữ `calib_min_frames: 3` và `yaw_jump_deg: 120` vì nếu để quá nhạy thì số cờ tăng vọt, cả nhóm sẽ nhanh chóng cạn quỹ 30 lượt vào các cờ nhiễu mà không còn lượt dự phòng cho `sequence_05`. Nhờ cách lọc cờ gọn gàng, 4 sequence đầu nhóm chỉ tốn đúng 10 lượt, dư hẳn 20 lượt cho phần holdout và cuối cùng tổng cả bài chỉ dùng 14/30 lượt.

Trong quá trình ghi nhật ký, cờ khiến tôi chú ý nhất là hai dòng `implied_speed` báo 84 m/s cho track 4 và track 6 trên `sequence_03` ở đoạn frame 11–12. Khi đối chiếu tại frame 12 trên `cam01`, track 4 nhảy từ x = 23.03 m sang 31.48 m còn track 6 nhảy ngược từ 31.54 m về 23.09 m, chiều dài hai xe cũng đảo cho nhau (4.42 m và 4.48 m). Đây là cờ đúng 100%, nguyên nhân do người gán nhãn tráo ID (`LBL`).

Ban đầu tôi định cho nhóm mở ảnh kiểm tra đều trên cả 4 sequence, kể cả `sequence_02` dù script không báo cờ nào để cho chắc bụng. Nhưng sau khi xem lại bảng `track_health_02.csv` và bảng độ lệch từng camera thấy mọi chỉ số đều nằm rất sâu trong vùng an toàn (1.6 đến 3.1 px), tôi đổi ý và giữ lại lượt cho `sequence_05`. Quyết định này khá đúng vì lúc nhận `sequence_05`, nhóm có đủ quỹ để kiểm tra cả lỗi calibration trên `cam01` lẫn lỗi tráo ID của track 3 và track 8 mà vẫn dư 16 lượt.

Để phân biệt calibration và đồng bộ trong lúc ghi nhật ký, tôi luôn yêu cầu mỗi khi gặp nghi ngờ lệch hình chiếu trên một camera thì phải cặp đôi đúng hai lượt xem: một lượt vào xe đỗ và một lượt vào xe chạy ở cùng frame. Nếu cả hai đều lệch xấp xỉ nhau như `cam03` sequence 01 (19.0 px và 23.6 px) hay `cam01` sequence 05 (14.6 px và 10.9 px) thì chốt calibration; còn nếu xe đỗ khớp (0.8 px) mà xe chạy lệch xa (18.4 px) như `cam05` sequence 03 thì chốt lỗi đồng bộ.

## 3. Bằng chứng

Tôi là người quản lý và rà soát toàn bộ 14 dòng trong `ket-qua/audit_log.csv`, kiểm tra định dạng CSV để không bị lỗi số cột và đối chiếu số lượng cờ đã xem sang bảng precision trong `ket-qua/check_report.md`.

## 4. Exit ticket

Câu 1: Trường hợp xe đỗ khớp nhưng xe chạy lệch 10 px nhiều khả năng bắt nguồn từ lệch đồng bộ thời gian giữa ảnh camera và dữ liệu 3D. Mã nguyên nhân gốc phù hợp là `SNS` hoặc `PRC`.

Câu 2: Việc khóa ngưỡng bằng tag `lock-d27` trước khi chạy `sequence_05` giúp chứng minh bộ luật và ngưỡng nhóm xây dựng thực sự tổng quát được sang dữ liệu mới, thay vì dò đáp án ngược từ tập kiểm tra để sửa thông số cho đẹp.

Câu 3: Cờ `implied_speed` báo 80 m/s ở một xe con thường xuất phát từ hai khả năng: tráo ID giữa hai xe ở gần nhau hoặc lỗi gán tọa độ hộp bị nhảy sai vị trí trong một frame. Ta dùng một lượt mở ảnh tại đúng frame bị nhảy tốc độ để kiểm tra xem hộp mang track ID đó có đang nằm đè lên một xe khác đã có ID cũ hay không; nếu hai xe đổi nhãn qua lại thì là tráo ID, còn nếu hộp bị kéo lệch ra ngoài vật thể thì là lỗi định vị cuboid.
