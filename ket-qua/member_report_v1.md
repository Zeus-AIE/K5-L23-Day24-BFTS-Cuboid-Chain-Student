# Tự đánh giá vòng 2 · BFTS

## M3 · Nguyễn Thế Phách

Ở lượt tác giả L3, tôi đối chiếu ảnh camera cùng frame và BEV, xác nhận và sửa 10 cờ che khuất. Hai vòng dùng cùng 6 frame, cùng cách tính và cùng bộ kiểm tra. [QC L3 vòng 2](audit/r2_L3_T_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Cờ script trên 10 cuboid ở lượt tác giả L3 | 4,72 (25/53) | ≤ 3,00 | 3,02 (16/53) |

Chỉ số giảm 36% so với vòng 1 và cao hơn mục tiêu 0,02 cờ trên 10 hộp. Riêng trong vòng 2, số cờ giảm từ 21 xuống 16 sau lượt tác giả vì script bỏ qua phép đo trục và tâm trên các hộp vừa xác nhận che khuất. Tôi giữ hình học vì phần vật bị che và các cờ còn mở cần được người kiểm đối chiếu thêm.

## M4 · Trịnh Đức Mạnh

Ở lượt tác giả L4 vòng 2, tôi kiểm lát cắt Top/Side/Front trên Data-VF cho toàn bộ 11 cờ ưu tiên (`7 R_DAY`, `4 R_SIZE`), hạ/nâng đáy 7 hộp về sát nền `|dz| ≤ 0,16 m` và thu chiều rộng 4 xe tải ôm sát mặt xe. Hai vòng dùng cùng 6 frame L4, cùng cách tính và cùng bộ luật `checks.py`. [QC L4 vòng 2](audit/r2_L4_T_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Cờ script trên 10 cuboid ở lượt tác giả L4 | 4,71 (41/87) | ≤ 3,00 | 2,99 (26/87) |

Chỉ số giảm **36,5%** so với vòng 1 và **đạt 100% mục tiêu** (`(2,99 − 4,71) / (3,00 − 4,71) = 1,00`). Toàn bộ 11 cờ `R_DAY` và `R_SIZE` đã về `0`; 26 cờ còn mở đều là `R_CENTER` trên mặt xe quay về cảm biến, giữ nguyên tâm và chuyển K1 (`M1`) đối chiếu thêm trên camera. Ở lượt K1 của L2 vòng 2, tôi kiểm 61 hộp bằng ảnh chiếu camera + LiDAR, xóa 1 hộp ma (`s01f55/9508`), sửa 2 hộp (`9677`, `9684`) và bật `occluded` cho 7 hộp, giảm cờ từ `3,28` xuống `2,00` cờ/10 hộp. [Audit L2 K1](audit/r2_L2_K1.csv)
