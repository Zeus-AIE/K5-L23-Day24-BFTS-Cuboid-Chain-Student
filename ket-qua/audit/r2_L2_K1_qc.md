# QC lượt K1 L2 · Vòng 2

M4 nhận `r2_L2_T.csv` ở commit `146cf27` (**61 hộp**, `20 cờ`). Đối chiếu ảnh chiếu 3D lên camera (`cam01`–`cam09`) và lát cắt Top/Side/Front trên Data-VF, bản K1 còn **60 hộp** (xóa 1 hộp ma, giữ nguyên ID 60 hộp còn lại), sửa hình học 2 hộp và bật `occluded` cho 7 hộp. [Audit K1](r2_L2_K1.csv)

| Lượt | Số hộp | Số cờ | Cờ/10 hộp |
| --- | ---: | ---: | ---: |
| T | 61 | 20 | 3,28 |
| K1 | 60 | 12 | 2,00 |

## Xử lý các ca ưu tiên từ lượt T

- **E6 / `R_DAY` (`s01f55/9508` — đã xóa):** Đối chiếu `cam01` và `cam07` xác nhận khung bao thân cây trên dải cây xanh, không có người hay xe đạp. Đã xóa hộp ma (`co_bi_script_co=co`).
- **E2 / `R_DAY` + E8 (`s01f55/9677` — đã sửa):** `cam03` xác nhận người đi xe đạp bị dải cây che phần dưới; đã bật `occluded=1` và nâng đáy từ `−1,81 m` lên `−1,35 m` (`h = 1,40 m`) khớp nền làn xe đạp. Hết cờ `R_DAY`.
- **E3 / `R_SIZE` (`s05f38/9684` — đã sửa):** `cam03`, `cam01` và lát cắt Front LiDAR cho thấy mặt sau van xanh rộng khoảng `2,05 m` trong khi hộp rộng `2,51 m` dư sang làn phải. Đã thu chiều rộng về `2,10 m` (dịch tâm `−0,125 m` theo trục ngang). Giữ lớp `Car` vì ảnh chỉ thấy mặt sau, chưa thấy đủ hông xe để đổi sang `Truck`. Hết cờ `R_SIZE`.
- **E8 (`occluded=1`, 6 hộp bổ sung theo `CR-01`):** Đã bật `occluded` cho `s01f55/9486`, `s03f25/9516`, `s03f25/9534`, `s04f05/9589`, `s04f05/9595`, `s04f33/9622` dựa trên bằng chứng từ 2 camera cùng frame. Năm cờ `R_CENTER` tự đóng do luật bỏ qua hộp `occluded`.

## Cờ còn mở chuyển K2 (`M3`)

| Cờ còn mở | Hộp | Kết quả đối chiếu |
| --- | --- | --- |
| E2 · `R_DAY` (1) | `s03f25/9516` | **Chờ phân xử.** `cam05` và `cam09` cho thấy dải cây phân cách che toàn bộ thân dưới và mặt đường dưới xe; mức nền ước lượng `−1,21 m` dính tán cây. Giữ đáy `−1,78 m` và đã bật `occluded=1`. |
| E7 · `R_CENTER` (11) | `s01f55`: `9483`, `9487`; `s03f38`: `9550`; `s04f05`: `9590`, `9593`, `9597`; `s04f33`: `9619`, `9621`; `s05f38`: `9641`, `9643`, `9684` | Giữ tâm. Đối chiếu ảnh chiếu camera và BEV cho thấy khung ôm sát xe, hướng đầu đúng; trung điểm LiDAR lệch về phía mặt gần cảm biến do góc quét một mặt. |

K2 (`M3`) rà lại `s03f25/9516` (xác nhận phân xử nền) và kiểm nhanh `s05f38/9684` trước khi chốt `r2_L2_K2.csv`.
