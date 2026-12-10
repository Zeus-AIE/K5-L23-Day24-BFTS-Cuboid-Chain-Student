# QC lượt K2 L2 · Vòng 2

M3 nhận `r2_L2_K1.csv` từ M4 ở commit `5f5cef1`. Sau khi rà ảnh chiếu camera và BEV, giữ 60 cuboid và toàn bộ ID trên 6 frame. Cổng QC trên bản K2 ghi 12 cờ, tương đương 2,00 cờ trên 10 hộp. Lượt K2 không có lỗi mới được xác nhận để ghi vào audit tổng.

| Cờ | Hộp | Kết quả đối chiếu |
| --- | --- | --- |
| E2 · `R_DAY` | `s03f25/9516` | **Chờ phân xử.** Cam05/cam09 cho thấy dải cây che phần dưới xe. Dữ liệu có 45 điểm trong dấu chân hộp, nhưng không có điểm nào trong khoảng ±0,20 m quanh đáy hoặc trong bốn dải sát biên hộp rộng 1 m. Giữ nguyên đáy vì chưa xác định được mặt đường tại vị trí xe. |
| E7 · `R_CENTER` | `s05f38/9684` | Cam01/cam03 cho thấy biên đuôi van xanh nằm trong khung sau khi K1 thu rộng về 2,10 m. Ảnh chỉ cho thấy đuôi và một phần hông. Giữ tâm, kích thước và lớp hiện tại. |
| E7 · `R_CENTER` | `s01f55/9483,9487`; `s03f38/9550`; `s04f05/9590,9593,9597`; `s04f33/9619,9621`; `s05f38/9641,9643` | Giữ tâm vì ảnh chiếu trên các góc nhìn hữu ích vẫn bao thân xe. Một số góc chủ yếu thấy đầu hoặc đuôi, hoặc bị xe gần che, nên trung điểm cụm LiDAR chưa đủ căn cứ để dịch toàn bộ hộp. |

**Bàn giao phân xử:** M1 (Lã Thái Hòa), người phụ trách nghiệm thu QC5, nhận ca `L2/s03f25/9516` để xác minh mặt đường ở Side/Front hoặc ghi rõ chưa đủ bằng chứng. Đến khi có kết luận, giữ nguyên đáy và ghi ca là chờ phân xử trong QC5; không tính đây là lỗi E2 đã xác minh.
