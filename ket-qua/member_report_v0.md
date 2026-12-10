# Tự đánh giá vòng 1 · BFTS

## M1 · Lã Thái Hòa

Ở lượt K1 của L5, tôi đối chiếu camera và LiDAR trên 6 frame, sửa 3 hộp và thêm 2 vật thiếu hộp. Tôi ghi 8 lỗi kèm bằng chứng. [Audit L5 K1](audit/r1_L5_K1.csv)

Ở lượt tác giả L1 vòng 2, tôi sẽ mở các ca có cờ và xác minh trên camera, Top, Side hoặc Front trước khi sửa. Ca thiếu bằng chứng sẽ được ghi lại để phân xử.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L1 | 4,47 (38 cờ / 85 hộp) | ≤ 3,50 |

Đo hai bản tác giả L1 trên cùng 6 frame, cùng Data-VF và cùng bộ luật dùng cho phép so sánh. Chỉ số phản ánh số cờ cần rà soát. Ghi riêng cờ đã xác minh và lý do giữ cờ còn mở.

## M2 · Phan Lê Hoàng Phúc

Ở lượt K1 của L1, tôi đối chiếu camera và LiDAR trên 6 frame, xóa 14 hộp ma, thêm 2 vật thiếu hộp (`s05f07/r1-L1-K1-9770`, `s05f43/r1-L1-K1-9772`), đổi lớp `s05f07/40` sang `Truck`, xoay 2 xe ngược đầu và chỉnh đáy, kích thước cho các hộp lơ lửng/chật. Tôi ghi 47 dòng lỗi kèm bằng chứng. [Audit L1 K1](audit/r1_L1_K1.csv)

Ở lượt tác giả L2 vòng 2, tôi sẽ chạy `checks.py` trước khi lưu, rà toàn bộ các ca `R_CENTER` (18 cờ), `R_DAY` (5 cờ) và `R_SIZE` (1 cờ) trên Top, Side, Front và camera để giảm sai lệch tâm, đáy chạm nền và kích thước; các ca thiếu điểm nền hoặc bị che khuất một phần sẽ ghi rõ căn cứ giữ lại.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L2 | 3,81 (24 cờ / 63 hộp) | ≤ 2,50 |

Đo hai bản tác giả L2 (`r1_L2_T.csv` và `r2_L2_T.csv`) trên cùng 6 frame, cùng Data-VF và cùng bộ luật `checks.py`. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại các cờ còn mở.

## M3 · Nguyễn Thế Phách

Ở lượt K2 của L1, tôi đối chiếu ảnh camera với snapshot K1 và sửa 7 lỗi trên 6 hộp, gồm 2 lỗi phân lớp Car/Truck và 5 lỗi cờ che khuất. Bản xuất giữ 73 ID trên 6 frame. [Audit L1 K2](audit/r1_L1_K2.csv)

Ở vòng 2, tôi sẽ mở các hộp L3 có cờ trong CVAT và đối chiếu ảnh camera cùng frame với LiDAR trước khi xuất bản tác giả. Tôi sẽ ưu tiên tâm, đáy và hướng hộp khi dữ liệu cho phép xác định rõ.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L3 | 4,72 (25 cờ / 53 hộp) | ≤ 3,00 |

Tính số cờ chia số cuboid được script kiểm rồi nhân 10. Dùng cùng sáu frame L3, cùng bộ luật `checks.py` ở commit `bcae5d6` và cùng dữ liệu Data-VF để so sánh `r1_L3_T.csv` với `r2_L3_T.csv`. Số cờ đo khối lượng cần rà soát. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại cờ còn mở.

## M4 · Trịnh Đức Mạnh

Ở lượt K1 của L3, tôi kiểm 53 cuboid trên 6 frame đối chiếu LiDAR và camera: xóa 3 hộp ma (`7934`, `7941`, `7964`), thêm 3 vật thiếu hộp trên `s02f06` (`r1-L3-K1-4237`, `r1-L3-K1-4238`, `r1-L3-K1-4239`) và sửa kích thước, đáy, tâm cho 3 hộp (`7966`, `7971`, `8111`). Tôi ghi 11 lỗi kèm số đo thực tế. [Audit L3 K1](audit/r1_L3_K1.csv)

Ở lượt tác giả L4 vòng 2, tôi sẽ chạy `checks.py` trước khi lưu, kiểm toàn bộ ca `R_DAY`, `R_SIZE`, `R_AXIS`, `R_CENTER` trên Side/Front/Top để giảm lỗi kích thước, lệch tâm và đáy (các lỗi K1/K2 đã bắt trên `s03f05` và `s01f54`), đồng thời đối chiếu camera để kiểm đủ cờ `occluded`.

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L4 | 4,71 (41 cờ / 87 hộp) | ≤ 3,00 |

Đo hai bản tác giả L4 (`r1_L4_T.csv` và `r2_L4_T.csv`) trên cùng 6 frame, cùng Data-VF và cùng bộ luật `checks.py`. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại các cờ còn mở do góc quét LiDAR một mặt.

## M5 · Nguyễn Huy Vượng

Ở lượt K1 của L4, tôi rà 87 cuboid trên 6 frame đối chiếu LiDAR và camera, sửa 3 hộp trên `s03f05` (vẽ lại hộp `4083` thành `r1-L4-K1-2698`, chỉnh tâm và kích thước cho `4087`, `4172`). Tôi ghi 5 lỗi kèm số đo thực tế. [Audit L4 K1](audit/r1_L4_K1.csv)

Ở lượt tác giả L5 vòng 2, tôi sẽ chạy `checks.py` trước khi lưu, rà riêng toàn bộ ca `R_DAY`, `R_AXIS`, `R_SIZE` và đối chiếu camera + Top/Side/Front để tránh bỏ sót hướng đầu, phân lớp Car/Truck và cờ `occluded` (các lỗi K1 đã bắt trên L5 ở vòng 1).

| Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L5 | 3,51 (26 cờ / 74 hộp) | ≤ 2,50 |

Đo hai bản tác giả L5 (`r1_L5_T.csv` và `r2_L5_T.csv`) trên cùng 6 frame, cùng Data-VF và cùng bộ luật `checks.py`. Kết quả vòng 2 sẽ ghi thêm số cờ đã xử lý và lý do giữ lại các cờ còn mở do góc quét LiDAR một mặt.
