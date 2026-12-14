# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): T006
- Lớp / Level: L23
- Nhánh thực hiện: C
- Repo nhóm: `K5-L23-Day27-T006-Fusion-Audit-Student`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Phạm Lâm Anh | 2A202603029 | lamanhpham0@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Nguyễn Viết Tiến | 2A202603140 | nguyenviettien161204@gmail.com | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Phạm Thanh Tùng | 2A202603159 | tungpham1824@gmail.com | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt) |
|   4 | Nguyễn Minh Đức | 2A202603059 | nguyenminhduc221202@gmail.com | P4 | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |
|   5 | Lâm Trung Hiếu | 2A202603048 | lamtrunghieuq@gmail.com | P5 | Điều phối (giữ giờ, 5 slide `present.pdf`, `group_report.md`) |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 4 (đứng yên, `speed_ms = 0.36`, lệch chiếu 1.3 px trên cam03)
- Xe chạy track: 7 (đang chạy, `speed_ms = 13.05`, lệch chiếu 3.0 px trên cam03)
- Nhân chứng đang bất đồng (nếu có): Không có — tại frame 0, điểm LiDAR, cuboid 3D và ảnh camera cả 3 góc đều khớp nhau (~1.0–3.0 px).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
