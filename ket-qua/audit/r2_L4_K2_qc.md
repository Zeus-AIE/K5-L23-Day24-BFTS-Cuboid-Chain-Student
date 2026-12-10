# QC lượt K2 của L4 · Vòng 2

M5 nhận `r2_L4_K1.csv` từ M1 ở commit `97fda9b`. Sau khi rà lại 87 cuboid trên 6 frame và đối chiếu ghi chú QC của lượt T (`M4`) và K1 (`M1`), bản K2 [r2_L4_K2.csv](../snapshots/r2_L4_K2.csv) giữ nguyên 87 hộp và toàn bộ ID; không phát sinh lỗi xác nhận mới ở lượt K2. [Audit K2](r2_L4_K2.csv)

| Lượt | Số hộp | Số cờ | Cờ/10 hộp |
| --- | ---: | ---: | ---: |
| T | 87 | 26 | 2,99 |
| K1 | 87 | 26 | 2,99 |
| K2 | 87 | 26 | 2,99 |

- **R_DAY / R_SIZE / R_AXIS / R_PTS / R_DUPLICATE (0):** Toàn bộ 11 cờ đáy và kích thước đã được xử lý về 0 từ lượt T; không phát sinh thêm lỗi hướng, hộp ma hay trùng hộp.
- **R_CENTER / E7 (26):** Đồng thuận với kết quả đối chiếu của K1 (`M1`) trên các ca tiêu biểu (`s01f54/4036`, `s04f59/4112`, `s05f44/4158`) và các hộp cùng nhóm: điểm LiDAR tập trung ở mặt xe hướng về cảm biến nên trung điểm cụm điểm lệch giả, chưa đủ căn cứ để dịch tâm hộp theo `[R-BFTS-06]`.

Khóa bản v1 của L4 tại `r2_L4_K2.csv` để đưa vào lấy mẫu QC 5 toàn nhóm.
