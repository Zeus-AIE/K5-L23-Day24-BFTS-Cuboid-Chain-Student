# QC lượt K1 L5 · Vòng 2

M2 nhận [bản tác giả của M5](../snapshots/r2_L5_T.csv), đối chiếu ảnh chiếu camera và LiDAR Data-VF theo guideline v1. Bật `occluded` cho ba hộp `s04f16/2549`, `s04f18/2562` và `s04f18/2571` vì cam05/cam06 cho thấy lan can che bánh hoặc thân dưới. Bản K1 giữ đủ 77 hộp và toàn bộ ID trên 6 frame. [Audit K1](r2_L5_K1.csv)

- **R_DAY (1)** · `s03f52/2534` vẫn chờ phân xử. Cam05 và cam06 cho thấy dải cây che thân dưới. Lát cắt có cụm điểm thân xe nhưng thiếu điểm mặt đường ngay dưới xe, nên giữ đáy và `occluded=1`.
- **R_CENTER (23)** · `s01f03`: 2513, 2517, 2525. `s03f52`: 2532, 2609. `s04f16`: 2545, 2546, 2550, 2553, 2554. `s04f18`: 2559, 2560, 2563, 2565, 2566, 2568, 2570, 2574, 2576, 2579. `s05f03`: 2582, 2583, 2586. Cụm điểm ở các ca mẫu 2513, 2559, 2554, 2565, 2574 và 2586 tập trung về một đầu hoặc một mặt. Giữ hình học khi chưa thấy đủ biên để xác nhận lệch tâm.

QC trên bản xuất vẫn có **24 cờ/77 hộp (3,12 cờ/10 hộp)**. Ba lỗi che khuất được tìm qua camera, ngoài các cờ của script. M1 nhận [bản K1](../snapshots/r2_L5_K1.csv) để làm K2.
