# QC lượt K1 của L4 · Vòng 2

M1 nhập bản `r2_L4_T.csv` vào CVAT local, rà 26 cờ tâm theo Top và đối chiếu thêm ảnh camera, lát cắt Side ở các ca tiêu biểu. Chưa xác nhận lỗi đủ căn cứ để sửa. Bản K1 giữ 87 hộp và toàn bộ ID trên 6 frame.

- `s01f54/4036`: Cam01 và cam03 cho thấy hộp bao sedan trắng. Điểm LiDAR tập trung ở một đầu và một cạnh.
- `s04f59/4112`: Cam09 cho thấy mặt trước xe. Điểm phía sau thưa nên chưa xác định được tâm dọc chính xác hơn.
- `s05f44/4158`: Cam07 và cam08 cho thấy ca-bin xe tải. LiDAR chủ yếu trả điểm ở ca-bin và một phần cạnh thùng, nên giữ tâm hiện tại.

Chạy lại `checks.py` trên bản xuất cho **26 cờ R_CENTER trên 87 hộp** (2,99 cờ/10 hộp). Bàn giao các cờ còn mở cho M5 rà K2. Lượt này không có dòng lỗi xác nhận để thêm vào audit tổng hợp.
