# Tự đánh giá vòng 1 · BFTS

## M3 · Nguyễn Thế Phách

Ở lượt K2 của L1, tôi đối chiếu ảnh camera với snapshot K1 và sửa 7 lỗi trên 6 hộp, gồm 2 lỗi phân lớp Car/Truck và 5 lỗi cờ che khuất. Bản xuất giữ 73 ID trên 6 frame. [Audit L1 K2](audit/r1_L1_K2.csv)

Ở vòng 2, tôi sẽ mở các hộp L3 có cờ trong CVAT và đối chiếu ảnh camera cùng frame với LiDAR trước khi xuất bản tác giả. Tôi sẽ ưu tiên tâm, đáy và hướng hộp khi dữ liệu cho phép xác định rõ.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L3 | 4,72 (25 cờ / 53 hộp) | ≤ 3,00 |

Tính số cờ chia số cuboid được script kiểm rồi nhân 10. Dùng cùng sáu frame L3, cùng bộ luật `checks.py` ở commit `bcae5d6` và cùng dữ liệu Data-VF để so sánh `r1_L3_T.csv` với `r2_L3_T.csv`. Số cờ đo khối lượng cần rà soát. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại cờ còn mở.
