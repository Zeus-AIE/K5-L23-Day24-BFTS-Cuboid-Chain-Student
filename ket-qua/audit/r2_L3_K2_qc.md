# QC lượt K2 L3 · Vòng 2

M4 nhận `r2_L3_K1.csv` từ M5 (**53 hộp**, `16 cờ`). Đối chiếu ảnh chiếu 3D lên camera (`cam01`–`cam09`) và lát cắt Top/Side/Front trên Data-VF, bản khóa v1 [r2_L3_K2.csv](../snapshots/r2_L3_K2.csv) giữ đủ 53 hộp và toàn bộ ID trên 6 frame, sửa 3 lỗi xác nhận mới ở lượt K2. [Audit K2](r2_L3_K2.csv)

| Lượt | Số hộp | Số cờ | Cờ/10 hộp |
| --- | ---: | ---: | ---: |
| T | 53 | 16 | 3,02 |
| K1 | 53 | 16 | 3,02 |
| K2 | 53 | 15 | 2,83 |

## Lỗi đã sửa ở lượt K2 (`M4`)

- **E1 nặng (`s05f39/8030` · `Car`, `co_bi_script_co=khong`):** `cam03` và `cam01` xác nhận van xanh chạy cùng chiều phía trước (thấy cửa hậu, biển số, đèn hậu), nhưng mũi hộp ban đầu (`yaw = 94,8°`) chỉ ngược về đuôi xe (cả T và K1 cùng bỏ lọt từ pre-label). Đã xoay `180°` về `274,8°` (cùng chiều với `8014` và `8111`).
- **E2 chính (`s02f24/7963` · `Car`, `co_bi_script_co=co`):** Mặt cắt Side và Front cho thấy mặt đường phẳng rõ tại `−1,91 m` trong khi đáy hộp lơ lửng tại `−1,59 m` (`+0,32 m`). Đã hạ nguyên hộp `−0,27 m` đưa đáy về `−1,86 m` (`dz = +0,05 m`, giữ `h = 1,66 m`). Hết cờ `R_DAY`.
- **E8 nhẹ (`s01f29/7904` · `Car`, `co_bi_script_co=khong`):** `cam08` và `cam09` cho thấy sedan trắng `7893` và dải cây che khuất phần lớn vị trí hộp. Đã bật `occluded=1`.

## Cờ còn mở khi khóa bản v1 của L3

| Cờ còn mở | Hộp | Kết quả đối chiếu |
| --- | --- | --- |
| E2 · `R_DAY` (3) | `s01f29/7896`, `7904`, `8107` | **Chờ phân xử.** Dải cây phân cách hoặc xe gần che phần chân bánh khiến mức nền ước lượng từ vùng lân cận dính tán cây/vật cản. Giữ đáy hiện tại. |
| E7 · `R_CENTER` (12) | `s01f29/7889,7892,7893,7894`; `s02f06/7927,8109,r1-L3-K1-4237`; `s04f50/7994,7996,7997`; `s05f39/8014,8030` | Giữ tâm. Đối chiếu ảnh chiếu camera và BEV cho thấy khung ôm sát xe, hướng đầu đã khớp (sau khi xoay `8030`); trung điểm cụm LiDAR lệch do góc quét một mặt. |

Khóa bản v1 của L3 tại `r2_L3_K2.csv` để đưa vào lấy mẫu QC 5 toàn nhóm.
