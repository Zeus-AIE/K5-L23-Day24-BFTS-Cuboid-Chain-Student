# QC lượt K1 L3 · Vòng 2

M5 nhận `r2_L3_T.csv` từ M3 ở commit `ae0f84b` (53 hộp trên 6 frame, đã cập nhật 10 cờ `occluded=1` theo bằng chứng camera). Bản bàn giao [r2_L3_K1.csv](../snapshots/r2_L3_K1.csv) giữ nguyên 53 hộp và toàn bộ ID; không phát sinh thêm lỗi xác nhận mới ở lượt K1. [Audit K1](r2_L3_K1.csv)

| Lượt | Số hộp | Số cờ | Cờ/10 hộp |
| --- | ---: | ---: | ---: |
| T | 53 | 16 | 3,02 |
| K1 | 53 | 16 | 3,02 |

| Cờ còn mở | Hộp | Kết quả đối chiếu cho K2 (M4) |
| --- | --- | --- |
| E2 · `R_DAY` (4) | `s01f29/7896,7904,8107`; `s02f24/7963` | **Chờ phân xử / giữ đáy.** Dải cây, lan can hoặc xe gần che phần chân bánh khiến nền ước lượng từ vùng xung quanh chưa đủ căn cứ chỉnh đáy trực tiếp. K2 kiểm lại ở Side/Front trước khi đóng hồ sơ. |
| E7 · `R_CENTER` (12) | `s01f29/7889,7892,7893,7894`; `s02f06/7927,8109,r1-L3-K1-4237`; `s04f50/7994,7996,7997`; `s05f39/8014,8030` | **Giữ tâm.** Các hộp đều đã qua K1/K2 vòng 1 và chưa có đủ bằng chứng biên đầu/đuôi để dịch theo trung điểm LiDAR một mặt. Chuyển K2 đối chiếu thêm theo `[R-BFTS-06]`. |

Bốn luật `R_AXIS`, `R_SIZE`, `R_PTS`, `R_DUPLICATE` ghi nhận **0 cờ**. M4 nhận K2 vòng 2 từ `r2_L3_K1.csv`.
