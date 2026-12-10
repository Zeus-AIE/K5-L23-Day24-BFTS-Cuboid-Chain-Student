# Chuyền lượt CVAT từ xa qua repo BFTS

Dùng quy trình này cho hồ sơ nộp sau khi LC đồng ý cho kiểm trên task local ở mỗi máy. [Quy định gốc](../RULES.md) yêu cầu K1 và K2 kiểm trên task của tác giả. LC đã ghi nhận bộ frame, còn cách chuyền từ xa cần được xác nhận riêng.

Mỗi lượt vẫn do người trong `schedule.csv` hoặc `schedule_r2.csv` thực hiện. Người kiểm làm việc tuần tự trên đúng snapshot của lượt trước. Mỗi máy dùng Data‑VF cục bộ để dựng point cloud và ảnh, còn GitHub giữ các snapshot CSV và audit.

## Ví dụ M2 làm K1 vòng 1 của L1

1. Pull `main` khi cây làm việc sạch. Lấy 6 mã L1 từ lịch. Trong PowerShell ở thư mục repo Day 24, ghi đúng danh sách đó vào tệp cục bộ.

   ```powershell
   New-Item -ItemType Directory -Path local -Force | Out-Null
   ((Import-Csv ket-qua/schedule.csv | Where-Object lat -eq 'L1').frames -split '\s+') |
     Set-Content -Encoding UTF8 local/frames_L1.txt
   ```

2. Tạo task CVAT 3D **trống** từ repo Day 14 theo [hướng dẫn tạo task](lab-24.md#tạo-task-cvat-3d). Dùng `--frames` trỏ tới tệp trên, đặt tên riêng cho lượt, chẳng hạn `DAY24-BFTS-L1-R1-K1`, và để công cụ tạo đủ năm lớp có thuộc tính `pp_id`. Đưa đúng ID task local vào lệnh sau. Script sẽ nhập `ket-qua/snapshots/r1_L1_T.csv` và kiểm khớp cả sáu frame với lịch.

   ```powershell
   python -X utf8 scripts/handoff.py import --round 1 --part L1 --stage K1 --task 123 --user TEN_DANG_NHAP
   ```

3. Kiểm trên CVAT theo guideline. Ghi lỗi vào bản nhật ký riêng của lượt, theo cột của [mẫu vòng 1](../templates/audit_log_r1.csv) hoặc [mẫu vòng 2](../templates/audit_log_r2.csv). Cột `box_id` dùng `pp_id` của hộp trong snapshot **trước khi sửa**. Đối chiếu bảng ID trong `local/handoff/` nếu đổi lớp làm mất thuộc tính. Với E5, ghi frame và vị trí vật thiếu. Lưu CVAT trước khi xuất.

   ```powershell
   python -X utf8 scripts/handoff.py export --round 1 --part L1 --stage K1 --task 123 --user TEN_DANG_NHAP
   ```

   Lệnh ghi `ket-qua/snapshots/r1_L1_K1.csv`. Hộp cũ giữ ID khi chỉnh hình học hoặc đổi lớp tại chỗ. Hộp tạo mới có ID dạng `r1-L1-K1-<ID CVAT>`. Giữ bảng ID cục bộ đến hết lượt. Nếu CVAT dùng cổng khác, thêm cùng một `--host` vào cả hai lệnh.

4. Commit snapshot đúng tên và báo người tiếp theo chỉ bắt đầu sau khi snapshot đã lên `main`. Chuyển nhật ký lượt cho M5 gom vào `audit_log_r1.csv` hoặc `audit_log_r2.csv`. M3 dùng cùng cách với `--stage K2`, script sẽ lấy `r1_L1_K1.csv`. L5 và L4 tra đúng người trong lịch. Vòng 2 bắt đầu từ `r1_L<n>_K2.csv` ở lượt T và chạy cổng QC trước mỗi lần chuyền.

Để đối chiếu một lượt, ghi lại mã commit chứa snapshot đầu vào và ID task trong sổ tay cục bộ. Công cụ dừng nếu snapshot đầu vào đổi sau khi nhập. Dữ liệu VF, ảnh, ZIP và bảng ID cục bộ giữ ngoài các commit. Khi gom audit, chạy `python -m labkit --checkpoint round-1` để soát vòng 1.
