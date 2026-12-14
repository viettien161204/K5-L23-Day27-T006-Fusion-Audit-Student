# Báo cáo cá nhân — Lâm Trung Hiếu (2A202603048)

## 1. Thông tin thành viên

Họ tên: Lâm Trung Hiếu
MSSV: 2A202603048
Email: lamtrunghieuq@gmail.com
Bí danh và vai trò trong nhóm: P5, Điều phối (giữ nhịp thời gian cho hai mốc cứng phút 80 và 135, tổng hợp `report/team/group_report.md` và dựng 5 slide `ket-qua/present.pdf`).

## 2. Phần việc phụ trách và đóng góp cụ thể

Vai trò của tôi là bám sát lịch 180 phút để cả nhóm không bị sa đà vào việc nhìn ảnh quá lâu mà quên mốc khóa `lock-d27`. Khi nhóm bàn về ngưỡng, tôi đề nghị ưu tiên hoàn thành gọn 6 ngưỡng cơ bản trước rồi mới mở rộng thêm hai luật mới của nhánh B (`floating` và `point_drop`) cùng phân tích CUSUM và hồi quy của nhánh C để vừa kịp giờ vừa lấy được bằng chứng thuyết phục cho phần trình bày. Sau khi có đủ số liệu từ 5 sequence, tôi tổng hợp toàn bộ kết quả thành báo cáo nhóm và đưa các con số cốt lõi, biểu đồ hồi quy và biểu đồ độ lệch theo frame vào 5 slide trong `ket-qua/present.pdf`, đảm bảo không dán ảnh chụp dữ liệu theo đúng quy định.

Cờ tôi chọn đưa lên slide minh họa và kiểm tra kỹ cùng nhóm là `moving_only` trên `cam05` của `sequence_03` ở đoạn frame 0 đến 9. Số liệu cho thấy xe đỗ khớp rất sát với trung vị chỉ 2.1 px (riêng track 5 ở frame 0 chỉ lệch 0.8 px), trong khi xe chạy lệch trung vị từ 10.0 đến 15.5 px (track 7 lệch 18.4 px) tạo ra độ chênh `moving - static` tới 9.7 px. Cờ này báo đúng và là ví dụ cực rõ để giải thích lỗi đồng bộ (`SNS`/`PRC`) trong buổi trình bày.

Lúc đầu khi mới đọc đề, tôi định chỉ dừng ở nhánh A cho an toàn vì sợ chạy nhiều phần mở rộng sẽ trễ mốc phút 80. Tuy nhiên sau khi thấy P2 chạy xong bộ kiểm tra khá nhanh và 4 sequence đầu chỉ ra đúng 8 cờ rất sạch, tôi thống nhất với cả nhóm chuyển sang nhánh C để bổ sung biểu đồ hồi quy và CUSUM. Thực tế là phần biểu đồ nhánh C giúp slide 3 và slide 4 trực quan hơn hẳn khi nhìn ngay được frame 8 của `sequence_01` và frame 12 của `sequence_05`.

Theo góc nhìn tổng hợp để thuyết trình, bằng chứng thuyết phục nhất giúp phân biệt calibration với đồng bộ là đặt hai biểu đồ hồi quy độ lệch theo vận tốc cạnh nhau. Nhìn vào độ dốc và hệ số chặn sẽ thấy ngay sự khác biệt: lỗi calibration tạo đường nằm ngang ở mức cao (~20.7 px, dốc ~0), còn lỗi đồng bộ tạo đường đi lên từ gần gốc tọa độ (chặn ~0.5 px, dốc +2.17 px/(m/s)).

## 3. Bằng chứng

Tôi phụ trách biên tập `report/team/group_report.md`, thiết kế nội dung 5 slide kèm biểu đồ trong `ket-qua/present.pdf`, đồng thời rà soát checklist nộp bài giữa `TEAM.md`, `ket-qua/` và `report/team/` trước mốc phút 135.

## 4. Exit ticket

Câu 1: Khi xe đỗ khớp ảnh mà xe chạy lệch khoảng 10 px, nguyên nhân nằm ở sự lệch đồng bộ thời gian giữa cảm biến camera và LiDAR/nhãn 3D, tương ứng với mã nguyên nhân gốc `SNS` hoặc `PRC`.

Câu 2: Cần khóa ngưỡng trước khi chạy `sequence_05` để đảm bảo quá trình kiểm thử trên tập holdout diễn ra công bằng, tránh việc vô tình chỉnh ngưỡng theo lỗi đã biết của tập kiểm tra khiến kết quả đánh giá bị sai lệch.

Câu 3: Một xe con bị báo `implied_speed` tới 80 m/s thường do hai nguyên nhân: tráo track ID với một xe khác ở gần hoặc lỗi nhảy vị trí cuboid đột ngột do thao tác gán nhãn sai. Chỉ cần mở một lượt ảnh ở đúng frame chuyển tiếp để đối chiếu: nếu thấy hai xe đổi ID qua lại cho nhau thì là tráo ID, còn nếu hộp nhảy lệch khỏi xe thật sang khoảng không thì là lỗi tọa độ nhãn.
