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
| Sai số đáy trung bình | ≤ 0,20 m (cùng kích thước: 4 điểm) | *Chờ Coach chiếu* | Bộ v1 khóa còn 6 cờ `R_DAY` nghi E2 chờ phân xử thiếu điểm nền |
| Sai số kích thước trung bình (max rel error L/W/H) | ≤ 15% | *Chờ Coach chiếu* | Bộ v1 khóa còn 2 cờ `R_SIZE` ở L1 (`55`, `40`); L2–L5 có 0 cờ `R_SIZE` |

## 3. Nhận xét dự kiến và rủi ro chính trước khi mở Gold

- **Điểm mạnh:** Toàn bộ 5 phần việc đã qua đủ 2 vòng kiểm chéo `T → K1 → K2` (đổi chỗ K1/K2 ở vòng 2); số lỗi audit giảm **77,2%** (`92 → 21` dòng `luot=2, 3`), tổng cờ trên bộ v1 khóa còn **97 cờ / 350 hộp** (`86 R_CENTER`, `6 R_DAY`, `3 R_AXIS` trên L1, `2 R_SIZE` trên L1, `0 R_PTS`, `0 R_DUPLICATE`).
- **Rủi ro đã nhận diện từ nghiệm thu QC 5 (quyết định `REWORK`):**
  1. **Trong mẫu 60 cuboid ([qc5.csv](qc5.csv)):** có `1` lỗi `E4 nặng` (`QC48` `L4/s04f59/4107`: hộp `Car` trùm lên `Cyclist` + người đi bộ), `1` lỗi `E4 chính` (`QC04` `L1/s05f43/14`: xe tải thùng xanh gán `Car` và ngắn thùng), và `2` lỗi `E3 chính` (`QC07` `L1/s05f07/40` `w=3,16 m`, `QC09` `L1/s05f00/55` `w=3,11 m`).
  2. **Trong quét frame ([qc5-frames.csv](qc5-frames.csv)):** có `2` lỗi `E5 nặng` ở ≤30 m (`F01` `L1/s05f07` `Cyclist` tại `26,1 m`; `F06a` `L5/s04f18` `Cyclist` tại `28,0 m`) và `1` lỗi `E5 chính` (`F06b` `L5/s04f18` `Car` tại `44,2 m`) sẽ làm giảm trực tiếp Recall/F1 khi so Gold.
  3. **Hình học còn mở:** `6` ca nghi `E2` chờ phân xử thiếu điểm nền dưới xe có thể ảnh hưởng sai số đáy trung bình nếu lệch >0,20 m, và `86` ca `R_CENTER` cần đối chiếu tỷ lệ cặp có BEV-IoU trong dải `0,50–<0,70` (E7).
