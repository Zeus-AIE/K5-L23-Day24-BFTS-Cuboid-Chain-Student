# QC lượt K1 L1 · Vòng 2

M3 nhận `r2_L1_T.csv` ở commit `0c1a78c`. Bản K1 giữ 73 cuboid và ID trên 6 frame. Bật `occluded` cho 4 hộp dựa trên ảnh camera. [Audit K1](r2_L1_K1.csv)

| Lượt | Số hộp | Số cờ | Cờ/10 hộp |
| --- | ---: | ---: | ---: |
| T | 73 | 22 | 3,01 |
| K1 | 73 | 20 | 2,74 |

Hai cờ `R_CENTER` ở `s03f07/61` và `s05f07/26` hết xuất hiện sau khi bật che khuất vì luật bỏ qua hộp `occluded`. Số cờ giảm phản ánh thay đổi cờ che khuất. Các cờ script vẫn cần bằng chứng quan sát để xác nhận lỗi.

| Cờ còn mở | Hộp | Kết quả đối chiếu |
| --- | --- | --- |
| E1 · `R_AXIS` | `s02f15/82`, `s03f07/66`, `s05f00/55` | Giữ yaw. Cam01/cam03 thấy đuôi xe 82, cam09 thấy đầu xe 66 và cabin xe tải 55. Điểm trong hộp phủ khoảng 12–15% chiều dài nên trục điểm bị chi phối bởi mặt xe nhìn thấy. |
| E2 · `R_DAY` | `s05f07/32` | **Chờ phân xử.** Cam05/cam09 cho thấy dải cây và xe gần che phần thấp. Đáy lệch −1,35 m so với nền ước lượng trong vùng lân cận, nhưng chưa xác định được nền ngay dưới xe. Giữ đáy. |
| E3 · `R_SIZE` | `s05f00/55`, `s05f07/40` | Giữ kích thước. Ảnh chủ yếu cho thấy cabin; dải phân vị LiDAR chỉ phủ khoảng 12% chiều dài hai xe tải. Chưa xác định được biên thùng sau để thu hộp. |
| E7 · `R_CENTER` | `s03f07/57,59`; `s05f00/43,49`; `s05f07/24,27,30` | Giữ tâm. So ảnh chiếu trước/sau khi thử dịch theo trung điểm LiDAR. Hộp dịch về phía mặt gần làm biên trước hoặc sau kém khớp ở ít nhất một góc nhìn, hoặc ảnh chưa đủ để xác nhận mức lệch trên 0,30 m. |
| E7 · `R_CENTER` | `s05f43/1,7,8,9,11,91,r1-L1-K1-9772` | Giữ tâm. Các xe xa có ít điểm hoặc bị che ở một góc. Với van 91, dịch thử 0,95 m về phía đuôi làm đáy hộp vượt bánh sau trên cam01/cam03. Với van trắng `r1-L1-K1-9772`, dịch thử 0,37 m làm biên thay đổi theo từng camera và chưa đủ căn cứ để đổi tâm. |

K2 ưu tiên xem lại `s05f07/32` ở Side/Front và ghi kết quả phân xử trước khi đóng hồ sơ QC.
