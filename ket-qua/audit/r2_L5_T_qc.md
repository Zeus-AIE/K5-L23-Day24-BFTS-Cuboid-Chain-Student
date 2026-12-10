# QC lượt tác giả L5 · Vòng 2

M5 nhận `r1_L5_K2.csv` (77 hộp trên 6 frame, đã tích hợp toàn bộ sửa lỗi K1 của M1 và K2 của M2 ở vòng 1) và chạy cổng QC `checks.py` theo guideline v1. Bản bàn giao [r2_L5_T.csv](../snapshots/r2_L5_T.csv) giữ nguyên 77 hộp, 6 frame và toàn bộ ID.

## Cờ còn mở cho M2 (K1 vòng 2)

- **R_DAY / E2 (1)** · `s03f52/2534` (`Car`, `occluded=1`): Đối chiếu audit vòng 1 (`r1_L5_K1.csv`), `cam05` và `cam06` chỉ thấy nóc xe do dải cây che phần lớn thân dưới, thiếu điểm nền tin cậy ngay dưới bánh. Giữ đáy hiện tại và chuyển K1 rà lại ở Side/Front hoặc ghi chờ phân xử.
- **R_CENTER / E7 (23)** · `s01f03`: `2513`, `2517`, `2525`. `s03f52`: `2532`, `2609`. `s04f16`: `2545`, `2546`, `2550`, `2553`, `2554`. `s04f18`: `2559`, `2560`, `2563`, `2565`, `2566`, `2568`, `2570`, `2574`, `2576`, `2579`. `s05f03`: `2582`, `2583`, `2586`. Giữ tâm hiện tại vì cụm điểm LiDAR phân bố lệch về mặt gần cảm biến nên trung điểm dễ lệch giả dù khung ôm thân xe; chuyển K1 kiểm từng hộp theo `[R-BFTS-06]`.
- **R_AXIS / R_SIZE / R_PTS / R_DUPLICATE (0)** · Không còn cờ ở bốn luật này.

QC trên bản xuất ghi **24 cờ/77 hộp (3,12 cờ/10 hộp)**, giảm từ **3,51 cờ/10 hộp (26/74)** ở lượt tác giả vòng 1 (`r1_L5_T.csv`), đạt 38,6% khoảng tiến tới mục tiêu **≤ 2,50 cờ/10 hộp**. Các cờ mở là ca cần đối chiếu và chưa tính là lỗi đã xác nhận. M2 nhận K1, sau đó bàn giao cho M1 nhận K2.
