# Báo cáo cá nhân — Nguyễn Minh Đức (2A202603059)

## 1. Thông tin thành viên

Họ tên: Nguyễn Minh Đức
MSSV: 2A202603059
Email: nguyenminhduc221202@gmail.com
Bí danh và vai trò trong nhóm: P4, Trưởng QC (phụ trách tổng hợp phiếu `ket-qua/qc6.csv`, viết quyết định bàn giao `ket-qua/decision.md` và soát bằng chứng số liệu).

## 2. Phần việc phụ trách và đóng góp cụ thể

Ở vai trò Trưởng QC, mối quan tâm lớn nhất của tôi là mọi kết luận đưa vào `qc6.csv` và `decision.md` đều phải đi kèm số đo cụ thể và khoanh vùng đúng đơn vị nhỏ nhất có lỗi. Trước đó khi thảo luận ngưỡng, tôi nhấn mạnh phải giữ `calib_deg: 0.5` theo đúng tiêu chí bàn giao và kiểm lại `moving_px: 6.0` trên từng camera để đảm bảo không bỏ sót lỗi đồng bộ nhẹ. Sau khi nhóm chạy xong cả 4 sequence thực hành lẫn `sequence_05`, tôi trực tiếp rà từng cặp camera và sequence để chốt trạng thái `Release` cho toàn bộ `sequence_02` cùng các camera cảm biến sạch, đồng thời ghi rõ điều kiện mở lại đo đếm được cho từng mục `Rework`.

Cờ mà tôi đối chiếu kỹ nhất là `calib_step` trên `cam01` của `sequence_05` từ frame 12 đến 19. Giá trị đo được là 0.75 độ, vượt ngưỡng 0.5 độ nhưng thấp hơn khá nhiều so với mức 1.10 độ của `sequence_01`. Khi tách riêng xe đỗ và xe chạy từ frame 12 trở đi, xe đỗ lệch trung vị 13.4 px còn xe chạy lệch 12.4 px; CUSUM cũng chỉ đúng frame 12 làm điểm gãy. Nhờ đó tôi tự tin xác nhận đây là cờ đúng thuộc lỗi calibration (`SNS`) và chỉ yêu cầu hiệu chỉnh lại `cam01` từ frame 12 thay vì bắt làm lại cả sequence 05.

Một lần tôi tự điều chỉnh lại cách làm của mình là khi điền phiếu `qc6.csv` cho `sequence_04`. Thoạt đầu tôi định đánh `Release` hết cả ba dòng camera của `sequence_04` vì cả `cam01`, `cam03`, `cam05` đều không có lỗi calibration hay đồng bộ (độ lệch chỉ 1.8 đến 3.1 px). Nhưng nghĩ lại thì `sequence_04` vẫn đang vướng hai lỗi nhãn 3D nặng là track 5 dài 9.50 m và box ma track 90, nếu để `Release` hết trên `qc6.csv` thì sẽ mâu thuẫn với yêu cầu sửa nhãn. Vì vậy tôi giữ `Rework` với mã `LBL` trên phiếu và ghi rõ trong cột điều kiện rằng cảm biến ba camera đều sạch, chỉ cần xử lý riêng hai track lỗi đó.

Trong công việc QC, tôi tin nhất vào phép so sánh song song giữa độ lệch xe đỗ và xe chạy kết hợp kiểm tra xem lỗi có tạo bước nhảy theo thời gian hay không. Lỗi calibration tạo bước nhảy cố định trên cả xe đỗ lẫn xe chạy (như frame 8 ở `seq01 cam03` và frame 12 ở `seq05 cam01`), trong khi lỗi đồng bộ giữ xe đỗ đứng yên ở mức ~2 px và chỉ kéo lệch những xe đang di chuyển.

## 3. Bằng chứng

Tôi chịu trách nhiệm lập và kiểm tra chéo toàn bộ 15 dòng trong `ket-qua/qc6.csv` cùng bảng quyết định và điều kiện mở lại trong `ket-qua/decision.md`, đảm bảo khớp tuyệt đối với `flags_01..04.csv`, `flags_holdout.csv` và kết quả nhánh C.

## 4. Exit ticket

Câu 1: Xe đỗ khớp ảnh trong khi xe chạy lệch 10 px cho thấy hệ thống không bị xoay góc gắn camera mà đang bị lệch thời gian giữa lúc chụp ảnh và lúc lấy khung LiDAR/nhãn 3D. Mã nguyên nhân gốc là `SNS` hoặc `PRC`.

Câu 2: Nếu không khóa ngưỡng trước khi chạy `sequence_05`, đội QC sẽ rơi vào tình trạng vừa đá bóng vừa thổi còi: chỉnh tiêu chuẩn cho hợp với kết quả nhìn thấy trên tập kiểm tra. Khóa tại tag `lock-d27` giúp đánh giá trung thực độ tin cậy của quy trình kiểm định khi áp dụng lên dữ liệu mới.

Câu 3: Khi một xe con có `implied_speed` vọt lên 80 m/s, hai khả năng chính là sự cố tráo ID giữa hai đối tượng (ID switch) hoặc lỗi nhảy tọa độ hộp trong một frame do gán nhầm. Chỉ cần một lượt mở ảnh tại đúng frame phát sinh bước nhảy để kiểm tra vị trí hộp mới: nếu hai đối tượng đổi nhãn cho nhau thì là tráo ID, còn nếu hộp bị dịch sai khỏi thân xe thật sang vùng trống thì là lỗi định vị nhãn.
