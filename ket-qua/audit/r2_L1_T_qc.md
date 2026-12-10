# QC lượt tác giả L1 · Vòng 2

M1 nhập `r1_L1_K2.csv` vào task CVAT local 5, kiểm các ca ưu tiên bằng ảnh camera chiếu cùng LiDAR và xuất `r2_L1_T.csv`. Snapshot giữ 73 hộp trên 6 frame, cùng ID và dữ liệu với đầu vào.

- **E1 (`82`, `66`, `55`):** Đối chiếu đầu và đuôi xe với ảnh camera. Giữ hướng hiện tại. `R_AXIS` có thể gắn cờ theo mặt xe quay về LiDAR và chỉ đo trục.
- **E2 (`32`):** Cam05 và cam09 cho thấy dải cây hoặc xe trước che thân dưới. Lát cắt thiếu nền ngay dưới xe, nên giữ đáy và chuyển K1 rà thêm.
- **E3 (`55`, `40`):** Ảnh và điểm mặt trước cho thấy xe tải. Giữ kích thước vì phần phía sau thưa điểm, chưa đủ bằng chứng để thu hộp hoặc đổi chiều dài.
- **E7 (16 cờ):** Chuyển K1 kiểm riêng từng hộp có cờ. Trung điểm các điểm nhìn thấy có thể lệch về một mặt, nên lượt T giữ tâm hiện tại.

QC trên bản xuất ghi **22 cờ/73 hộp**, tức **3,01 cờ/10 hộp** với cùng bộ kiểm tra. Mốc lượt tác giả vòng 1 là 4,47 cờ/10 hộp. Số cờ thấp hơn đã có ở bản K2 vòng 1 và được giữ nguyên qua lượt T vòng 2. Các cờ còn mở chưa được tính là lỗi đã xác nhận.
