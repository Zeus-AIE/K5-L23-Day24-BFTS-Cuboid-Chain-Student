# QC lượt tác giả L2 · Vòng 2

M2 rà bản `r1_L2_K2.csv` theo guideline v1 bằng ảnh camera chiếu cùng LiDAR Data-VF. Bản bàn giao [r2_L2_T.csv](../snapshots/r2_L2_T.csv) giữ 61 hộp, 6 frame và toàn bộ ID. Đã chỉnh đáy Cyclist `s01f55/9513` từ khoảng −1,74 m lên −1,44 m, giữ mặt trên và đủ 148 điểm trong hộp. Cờ R_DAY của hộp này đã hết. [Audit lượt T](r2_L2_T.csv)

## Cờ còn mở cho M4

- **R_DAY / E2 (3)** · `s01f55/9508` có cụm điểm hẹp sát dải cây, chưa đủ căn cứ lấy mức nền xung quanh làm nền ngay dưới bánh. `s01f55/9677` chỉ có 18 điểm trong hộp. `s03f25/9516` chỉ có 45 điểm và lát cắt thiếu mặt đường ngay dưới xe. Giữ đáy để K1 rà lại.
- **R_SIZE / E3 (1)** · `s05f38/9684` là van xanh, kích thước khoảng 4,50 × 2,51 × 2,29 m. Ảnh chủ yếu thấy đuôi và LiDAR thưa ở phần thân. Cần xác minh cấu hình khoang xe và biên hông trước khi đổi lớp hoặc thu hộp.
- **R_CENTER / E7 (16)** · `s01f55`: 9483, 9486, 9487. `s03f25`: 9534. `s03f38`: 9550. `s04f05`: 9589, 9590, 9593, 9595, 9597. `s04f33`: 9619, 9621, 9622. `s05f38`: 9641, 9643, 9684. Giữ tâm cho K1 đối chiếu biên vật. Ở các ca mẫu 9550, 9589, 9619 và 9641, điểm LiDAR dồn về các mặt gần cảm biến, nên trung điểm cụm điểm có thể lệch ngay cả khi khung vẫn ôm xe.

QC trên bản xuất còn **20 cờ/61 hộp (3,28 cờ/10 hộp)**, giảm từ 21 cờ trên đầu vào K2 và từ 3,81 cờ/10 hộp ở lượt tác giả vòng 1. Mục tiêu M2 **≤ 2,50 cờ/10 hộp** chưa đạt. Các cờ mở là ca cần đối chiếu. M4 nhận K1, sau đó bàn giao cho M3 nhận K2.
