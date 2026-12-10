# QC lượt tác giả L4 · Vòng 2

M4 xuất phát từ `r1_L4_K2.csv` (**87 hộp**, `37 cờ` = `4,25 cờ/10 hộp`), dựng lát cắt Top/Side/Front trên dữ liệu LiDAR cục bộ (`Data-VF`) để xác minh toàn bộ **11 cờ ưu tiên** (`7 E2/R_DAY`, `4 E3/R_SIZE`), chỉnh trực tiếp 11 hộp và xuất `r2_L4_T.csv`. Snapshot giữ đủ **87 hộp trên 6 frame** và giữ nguyên toàn bộ ID đầu vào.

- **E2 / `R_DAY` (7 hộp đã sửa về sai số đáy ≤ 0,20 m theo `CR-03`):**
  - `s01f54/4052` (`Cyclist`): đáy `−1,81 m → −1,30 m` (`dz: −0,52 → 0,00 m`, `h = 1,40 m`).
  - `s03f05/4088` (`Cyclist`): đáy `−2,18 m → −1,61 m` (`dz: −0,56 → 0,00 m`, `h = 1,40 m`).
  - `s03f05/4172` (`Cyclist`): đáy `−2,05 m → −1,60 m` (`dz: −0,47 → −0,02 m`, `h = 1,42 m`).
  - `s03f05/r1-L4-K1-2698` (`Car`): đáy `−2,15 m → −1,80 m` (`dz: −0,51 → −0,16 m`, giữ `h = 1,47 m`).
  - `s04f59/4112` (`Car`): đáy `−1,58 m → −1,82 m` (`dz: +0,31 → +0,07 m`, `h = 2,06 m` ôm nóc xe ở `+0,19 m`).
  - `s05f17/4120` (`Car` trên nhánh đường cao): đáy `−1,56 m → −0,90 m` (`dz: −0,80 → −0,14 m`, giữ `h = 1,46 m`).
  - `s05f17/4130` (`Car` trên nhánh đường cao): đáy `−1,38 m → −1,00 m` (`dz: −0,42 → −0,03 m`, giữ `h = 1,38 m`).
- **E3 / `R_SIZE` (4 hộp `Truck` đã thu chiều rộng sát cụm điểm mặt xe theo `CR-05`):**
  - `s05f17/4176`: `w: 3,03 → 2,80 m` (giữ cố định mặt hông xe thấy rõ trên LiDAR).
  - `s05f17/4178`: `w: 3,59 → 2,75 m` (ôm sát mặt đuôi xe rộng `2,64 m`).
  - `s05f44/4182`: `w: 3,26 → 2,78 m` (ôm sát mặt đuôi xe rộng `2,69 m`).
  - `s05f44/4183`: `w: 3,29 → 2,65 m` (ôm sát thân chữ L rộng `2,39 m`).
- **E7 / `R_CENTER` (26 cờ còn mở):** Giữ nguyên tâm hiện tại và chuyển K1 (`M1`) rà thêm trên CVAT + camera, vì cụm điểm LiDAR chỉ quét dày một mặt gần cảm biến làm trung điểm phân vị lệch giả.
- **`R_AXIS`, `R_PTS`, `R_DUPLICATE`:** `0` cờ.

Cổng QC trên `r2_L4_T.csv` ghi **26 cờ / 87 hộp**, tức **2,99 cờ / 10 hộp** với cùng bộ luật `checks.py` (giảm từ mốc lượt tác giả vòng 1 là **4,71 cờ / 10 hộp** = `41/87`, đạt mục tiêu vòng 2 **≤ 3,00**).
