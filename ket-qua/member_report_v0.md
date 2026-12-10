# Tự đánh giá vòng 1 · BFTS

## M1 · Lã Thái Hòa

Ở lượt K1 của L5, tôi đối chiếu camera và LiDAR trên 6 frame, sửa 3 hộp và thêm 2 vật thiếu hộp. Tôi ghi 8 lỗi kèm bằng chứng. [Audit L5 K1](audit/r1_L5_K1.csv)

Ở lượt tác giả L1 vòng 2, tôi sẽ mở các ca có cờ và xác minh trên camera, Top, Side hoặc Front trước khi sửa. Ca thiếu bằng chứng sẽ được ghi lại để phân xử.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L1 | 4,47 (38 cờ / 85 hộp) | ≤ 3,50 |

Đo hai bản tác giả L1 trên cùng 6 frame, cùng Data-VF và cùng bộ luật dùng cho phép so sánh. Chỉ số phản ánh số cờ cần rà soát. Ghi riêng cờ đã xác minh và lý do giữ cờ còn mở.

## M3 · Nguyễn Thế Phách

Ở lượt K2 của L1, tôi đối chiếu ảnh camera với snapshot K1 và sửa 7 lỗi trên 6 hộp, gồm 2 lỗi phân lớp Car/Truck và 5 lỗi cờ che khuất. Bản xuất giữ 73 ID trên 6 frame. [Audit L1 K2](audit/r1_L1_K2.csv)

Ở vòng 2, tôi sẽ mở các hộp L3 có cờ trong CVAT và đối chiếu ảnh camera cùng frame với LiDAR trước khi xuất bản tác giả. Tôi sẽ ưu tiên tâm, đáy và hướng hộp khi dữ liệu cho phép xác định rõ.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L3 | 4,72 (25 cờ / 53 hộp) | ≤ 3,00 |

Tính số cờ chia số cuboid được script kiểm rồi nhân 10. Dùng cùng sáu frame L3, cùng bộ luật `checks.py` ở commit `bcae5d6` và cùng dữ liệu Data-VF để so sánh `r1_L3_T.csv` với `r2_L3_T.csv`. Số cờ đo khối lượng cần rà soát. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại cờ còn mở.

## M5 · Nguyễn Huy Vượng

Ở lượt K1 của L4, tôi rà 87 cuboid trên 6 frame đối chiếu LiDAR và camera, sửa 3 hộp trên `s03f05` (vẽ lại hộp `4083` thành `r1-L4-K1-2698`, chỉnh tâm và kích thước cho `4087`, `4172`). Tôi ghi 5 lỗi kèm số đo thực tế. [Audit L4 K1](audit/r1_L4_K1.csv)

Ở lượt tác giả L5 vòng 2, tôi sẽ chạy `checks.py` trước khi lưu, rà riêng toàn bộ ca `R_DAY`, `R_AXIS`, `R_SIZE` và đối chiếu camera + Top/Side/Front để tránh bỏ sót hướng đầu, phân lớp Car/Truck và cờ `occluded` (các lỗi K1 đã bắt trên L5 ở vòng 1).

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L5 | 3,51 (26 cờ / 74 hộp) | ≤ 2,50 |

Đo hai bản tác giả L5 (`r1_L5_T.csv` và `r2_L5_T.csv`) trên cùng 6 frame, cùng Data-VF và cùng bộ luật `checks.py`. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại các cờ còn mở do góc quét LiDAR một mặt.
