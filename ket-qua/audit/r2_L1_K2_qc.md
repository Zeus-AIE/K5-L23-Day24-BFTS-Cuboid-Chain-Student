# QC lượt K2 L1 · Vòng 2

M2 nhận [bản K1 của M3](../snapshots/r2_L1_K1.csv), đối chiếu lại các ca ưu tiên bằng ảnh chiếu camera và LiDAR. Bản [L1 K2](../snapshots/r2_L1_K2.csv) giữ 73 hộp và toàn bộ ID trên 6 frame. Lượt K2 chưa xác nhận lỗi mới để thêm vào [audit](r2_L1_K2.csv).

- **R_DAY (1)** · `s05f07/32` vẫn chờ phân xử. Lát cắt có 141 điểm trong hộp, chủ yếu ở biên vật. Mức nền lân cận −0,47 m không có bằng chứng là mặt đường ngay dưới xe và cam05/cam09 cho thấy phần thấp bị che. Giữ đáy khoảng −1,82 m.
- **R_AXIS (3)** · `s02f15/82`, `s03f07/66`, `s05f00/55`. Giữ yaw sau khi đối chiếu dấu hiệu đầu/đuôi của K1 với bằng chứng camera, trong đó cam09 cho thấy đầu cabin xe tải 55.
- **R_SIZE (2)** · `s05f00/55`, `s05f07/40`. Hai ca có ảnh cabin rõ hơn phần thùng sau. Chưa đủ biên thùng để thu kích thước.
- **R_CENTER (14)** · `s03f07`: 57, 59. `s05f00`: 43, 49. `s05f07`: 24, 27, 30. `s05f43`: 1, 7, 8, 9, 11, 91, r1-L1-K1-9772. Giữ tâm theo đối chiếu camera và ghi chú K1. Cờ trung điểm cần thêm bằng chứng về biên vật để xác nhận lệch tâm.

QC trên bản K2 vẫn có **20 cờ/73 hộp (2,74 cờ/10 hộp)**. Chuyển ca đáy `s05f07/32` cho nhóm phân xử trước QC5.
