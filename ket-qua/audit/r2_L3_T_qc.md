# QC lượt tác giả L3 · Vòng 2

M3 nhận `r1_L3_K2.csv` từ M5, đối chiếu ảnh camera và BEV trên 6 frame, giữ 53 hộp và ID. Chỉnh `occluded` cho 10 hộp theo bằng chứng sau.

| Frame | ID | Bằng chứng |
| --- | --- | --- |
| `s01f29` | `7890`, `7896`, `8107`, `8110` | Cam05 và một trong cam06/cam09 thấy dải cây ở dải phân cách che bánh hoặc thân dưới. |
| `s02f06` | `7939` | Cam01 và cam03 thấy sedan gần che phần lớn xe phía trước. Chưa có đủ dấu hiệu để đổi yaw. |
| `s02f24` | `7957`, `7958`, `7960`, `7963`, `7971` | Lan can che bánh hoặc thân dưới ở cam05/cam06. Cam01, cam03 hoặc cam09 giúp đối chiếu vị trí từng xe. Hộp `7971` còn bị xe gần che ở cam09. |

Cổng QC trước khi chuyền ghi nhận **16 cờ trên 53 hộp (3,02 cờ/10 hộp)** so với 21 cờ trên bản nhận từ K2. Bốn cờ tâm và một cờ trục không còn xuất hiện vì bộ kiểm bỏ qua hai phép đo đó khi hộp có `occluded=1`. Hình học giữ nguyên.

- **4 cờ đáy E2 còn mở:** `s01f29/7896`, `7904`, `8107` và `s02f24/7963`. Dải cây, lan can hoặc xe gần che chân bánh trong ít nhất một góc. Mức nền tự động lấy từ vùng xung quanh. K1 kiểm ở Side/Front và xác nhận mặt đường tại vị trí vật trước khi sửa hoặc ghi chờ phân xử.
- **12 cờ tâm E7 còn mở:** `s01f29/7889,7892,7893,7894`, `s02f06/7927,8109,r1-L3-K1-4237`, `s04f50/7994,7996,7997`, `s05f39/8014,8030`. Giữ tâm hiện tại vì ảnh chiếu và BEV chưa đủ căn cứ để dùng trung điểm điểm nhìn thấy làm tâm toàn vật. K1 ưu tiên đối chiếu biên đầu/đuôi và phần bị che trước khi dời tâm.
