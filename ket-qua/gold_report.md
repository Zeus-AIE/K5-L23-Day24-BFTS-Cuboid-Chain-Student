# Báo cáo đối chiếu Gold · BFTS · Day 24

## 1. Bộ nhãn v1 đã khóa để đối chiếu Gold

Khóa tại commit `842da9ae15b7e676f31dd0ee549cf3e68f4b1429` (cùng bộ snapshot `r2_L<n>_K2.csv` dùng cho nghiệm thu QC 5). Bộ frame gồm **30 frame** (SEED `20261210`, SHA256 `7b36908545a9e275651f65efe569a45ef5454aa8bdbb8a8e197917e23c16e3b8`).

| Phần việc | Snapshot v1 khóa | Số frame | Số cuboid trong 50 m |
| --- | --- | ---: | ---: |
| L1 | `snapshots/r2_L1_K2.csv` | 6 | 73 |
| L2 | `snapshots/r2_L2_K2.csv` | 6 | 60 |
| L3 | `snapshots/r2_L3_K2.csv` | 6 | 53 |
| L4 | `snapshots/r2_L4_K2.csv` | 6 | 87 |
| L5 | `snapshots/r2_L5_K2.csv` | 6 | 77 |
| **Tổng** | **5 tệp v1** | **30** | **350** |

## 2. Kết quả đối chiếu Gold từ Coach

> **Trạng thái:** Chờ Coach công bố bảng điểm đối chiếu Gold trên bộ 30 frame đã chốt của nhóm BFTS. Nhóm không lưu hay tự tính dữ liệu Gold ngoài buổi theo đúng quy định `RULES.md`.

| Hạng mục chấm (Rubric 23 điểm) | Ngưỡng đạt tối đa | Kết quả Coach công bố | Ghi chú |
| --- | --- | --- | --- |
| F1 theo lớp (BEV-IoU ≥ 0,50, trung bình theo số hộp Gold) | F1 ≥ 0,85 (15 điểm) | *Chờ Coach chiếu* | Cặp BEV-IoU 0,50–<0,70 ghi riêng E7 |
| Ca ngược đầu (góc lệch > 90°) | 0 ca (4 điểm) | *Chờ Coach chiếu* | 1 ca: 3đ, 2 ca: 1đ, ≥3 ca: 0đ |
| Sai số đáy trung bình | ≤ 0,20 m (cùng kích thước: 4 điểm) | *Chờ Coach chiếu* | Vòng 2 có 6 ca nghi E2 chờ phân xử thiếu điểm nền |
| Sai số kích thước trung bình (max rel error L/W/H) | ≤ 15% | *Chờ Coach chiếu* | Vòng 2 còn 0 cờ `R_SIZE` trên cả 5 phần việc |

## 3. Nhận xét dự kiến và rủi ro chính trước khi mở Gold

- **Điểm mạnh:** Toàn bộ 5 phần việc đã qua đủ 2 vòng kiểm chéo `T → K1 → K2` (đổi chỗ K1/K2 ở vòng 2); các lỗi nặng Vòng 1 (`4` ca `E1 nặng` ngược đầu 180°, `6` ca `E5 nặng` ≤30 m) đã được sửa ở vòng 1–2; số cờ `R_AXIS` và `R_SIZE` trên bộ v1 khóa giảm về `0`.
- **Rủi ro cần theo dõi khi mở Gold:** 6 ca nghi `E2` đang chờ phân xử (vật bị cây/lan can che chân bánh) có thể ảnh hưởng sai số đáy trung bình nếu điểm nền thực tế chênh lớn hơn 0,20 m; các ca `R_CENTER` còn mở trên mặt xe quay về LiDAR cần đối chiếu tỷ lệ cặp có BEV-IoU nằm trong dải `0,50–0,70` (E7).
