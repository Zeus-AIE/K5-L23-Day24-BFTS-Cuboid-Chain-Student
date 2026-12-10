# Báo cáo script · BFTS

## Chạy thử trên pre-label

`checks.py` giữ ba luật mẫu về đáy, kích thước và mật độ LiDAR. Ba luật bổ sung tạo cờ để người kiểm mở lại ca tương ứng trên CVAT.

| Luật | Điều kiện gắn cờ | Mã | Số cờ trên pre-label |
| --- | --- | --- | ---: |
| `R_DAY` | Đáy lệch quá 0,30 m so với nền ước lượng | E2 | 83 |
| `R_SIZE` | Một chiều vượt dải kích thước theo lớp và dung sai của starter | E3 | 2 |
| `R_PTS` | Hộp có dưới 5 điểm | E6 | 1 |
| `R_AXIS` | Xe không bị che, có ít nhất 20 điểm và trục chính đủ rõ. Trục hộp lệch trục điểm hơn 30° | E1 | 12 |
| `R_DUPLICATE` | Hai hộp cùng frame có BEV-IoU trên 0,30 và giao theo chiều cao ít nhất 60% chiều cao hộp thấp hơn | E6 | 0 |
| `R_CENTER` | Hộp không bị che, có ít nhất 30 điểm. Dải phân vị 5–95% phủ ít nhất 60% theo cả hai chiều và trung điểm lệch quá 0,30 m theo ít nhất một trục hộp | E7 | 102 |

Chạy trên **375 hộp gợi ý ở 30 frame**. Số hộp và số cờ theo thứ tự L1–L5 lần lượt là **88/49**, **65/35**, **55/31**, **74/41**, **93/44**. Đây là số cờ thô trước khi tác giả sửa nhãn. Các cờ chưa được người kiểm xác nhận.

Ca ưu tiên kiểm trên L1 là `s02f15/p11`. Đáy hộp ở −1,50 m, cao hơn **0,38 m** so với mức nền ước lượng −1,88 m. Hình BEV và góc nhìn ngang cho thấy các điểm LiDAR phân bố lệch về một phía. Dùng Side, Front và camera để xác định mặt đường ngay dưới xe trước khi chỉnh đáy.

Sau lượt tác giả L1, snapshot `r1_L1_T.csv` có **85 hộp và 38 cờ**, so với **88 hộp và 49 cờ** trước lượt sửa. M1 quét ảnh chiếu trên cả 6 frame, dùng ảnh từ hai camera và LiDAR để thêm 3 vật thiếu hộp (`s03f34/89`, `s03f34/90`, `s05f43/91`), chỉnh rộng và cao xe tải `s05f00/55`, và đổi `s05f43/15` sang `Cyclist` với hộp ôm cả người và xe. Khi kiểm K1, đối chiếu thêm chiều dài xe tải `s05f00/55` vì dữ liệu chủ yếu thấy đầu xe.

## Kiểm thử luật mới bằng ca tự tạo

- `R_AXIS` bắt cụm 24 điểm có trục vuông góc với hộp và cho qua cụm thẳng trục. Hai hướng cách nhau 180° có chung trục, nên người kiểm dùng camera để xác định đầu xe.
- `R_DUPLICATE` bắt hai hộp ngang tầm, lệch tâm 0,20 m và chồng nhau. Hai hộp có cùng dấu chân nhưng ở hai cao độ tách biệt được bỏ qua.
- `R_CENTER` bắt cụm điểm có các biên dọc lệch về một phía khoảng 0,50 m. Cụm đối xứng và ca có `occluded=1` được bỏ qua. Góc quét chỉ thấy một phần thân xe vẫn có thể gây cờ nhầm.

## Đo với audit

Chờ snapshot `_T`, `_K1` và audit thực tế của từng vòng. Khi có đủ, dùng `scripts/script_eval.py` để tính recall bằng số cờ khớp trên số lỗi audit đối chiếu được, và precision bằng số cờ khớp trên số cờ. Mở lại các cờ chưa khớp trước khi phân loại cờ nhầm. Chưa có số precision, recall hoặc ca đúng/sai đã được người kiểm xác nhận.

Để chạy lại bộ kiểm tra toàn bộ hồ sơ hiện có, chạy từ thư mục gốc repo. Công cụ ghi cờ và báo cáo máy vào `local/bfts_review/`, rồi chạy checkpoint nộp bài. Khi một vòng có đủ snapshot và audit, công cụ tính thêm bảng precision/recall và báo cáo audit của vòng đó.

```powershell
python -X utf8 scripts/bfts_review.py --data-vf "DUONG_DAN_DATA_VF"
```
