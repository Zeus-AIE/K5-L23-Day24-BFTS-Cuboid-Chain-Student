# Guideline v1 · BFTS · Day 24 (Bản thảo chờ duyệt CR)

Áp dụng cho tác giả, K1 và K2 ở **Vòng 2**. Dùng cuboid **Shape** theo từng frame, kiểm trong bán kính ngang **50 m** tính theo tâm hộp. Dùng đúng năm lớp **Car, Truck, Bus, Pedestrian, Cyclist**. Đối chiếu Perspective, Top, Side, Front và tối thiểu **2 camera** cùng frame khi có trong khung hình.

> **Cổng QC Vòng 2:** Trước khi chuyền mỗi lượt (`T → K1 → K2`), tác giả và người kiểm bắt buộc chạy `python ket-qua/checks.py <snapshot> --data-vf ...` trên bản vừa lưu, xử lý các cờ đúng hoặc ghi rõ lý do giữ lại vào `audit_log_r2.csv` (cột `co_bi_script_co`).

| Rule ID | Tiêu chí gán và kiểm (v1) |
| --- | --- |
| `[R-BFTS-01]` Che khuất | Bật `occluded` khi xác định vật bị vật khác hoặc hạ tầng (lan can, xe phía trước, góc khuất) che một phần. Đối chiếu tối thiểu 2 camera cùng frame khi có thể để xác định phần bị che. Hộp bao cả phần nhìn thấy và phần khuất có căn cứ suy ra. Ghi **E8 nhẹ** nếu cờ sai. |
| `[R-BFTS-02]` Vật thưa điểm & chống sót | Dùng mốc quan sát khoảng **15–20% thể tích**. Trước khi lưu ở lượt T, quét toàn bộ camera + LiDAR trong **≤30 m** để tránh bỏ sót vật (**E5 nặng** ở ≤30 m, **E5 chính** ở >30–50 m). Hộp có **<5 điểm** (`R_PTS`) hoặc chồng lấp (`R_DUPLICATE`) phải xem lại để xóa hộp ma (**E6 chính**). |
| `[R-BFTS-03]` Hướng đầu xe | Căn mũi tên hộp về đầu xe trên Top. Mọi hộp bị `R_AXIS` gắn cờ hoặc xe có chiều dài `l ≥ 1,4 × w` bắt buộc kiểm cực đầu/đuôi bằng đèn pha, kính lái hoặc đèn hậu trên camera. **≤30°** đạt, **>30°–90°** là **E1 chính**, **>90°** là **E1 nặng**. |
| `[R-BFTS-04]` Đáy chạm đường | Kiểm ở Side hoặc Front. Căn đáy `z − h/2` theo mặt đường ngay dưới vật, **mục tiêu sai số ≤0,20 m** khi gán/sửa ở Vòng 2 để khớp chuẩn đánh giá Gold. Đáy lệch **>0,30 m** là **E2 chính**. Nếu thiếu điểm nền để đo, ghi ca chờ phân xử. |
| `[R-BFTS-05]` Phân lớp Car/Truck | Kiểm thân xe trên camera: bán tải có thùng hàng riêng, van hông kín không có dãy cửa kính hành khách hoặc có biển quảng cáo vận tải là **Truck**; sedan, SUV và van có dãy cửa sổ chở khách là **Car**. Ghi **E4 chính** khi sai Car/Truck hoặc Bus/Truck; **E4 nặng** khi nhầm Pedestrian/Cyclist. |
| `[R-BFTS-06]` Tâm và kích thước | Mọi hộp >30 điểm bị `R_CENTER` gắn cờ phải căn tâm theo biên cụm điểm trên Top (lệch tâm **≤0,30 m**, giữ BEV-IoU ≥ 0,70) và đo dài/rộng/cao lệch **≤15%** (`R_SIZE`). Nếu cụm điểm chỉ thấy 1 mặt nên trung điểm lệch giả, giữ nguyên kích thước có căn cứ và ghi rõ lý do trong audit. Các ca vượt ngưỡng là **E7 chính** (tâm) hoặc **E3 chính** (kích thước). |

**Ghi audit Vòng 2.** Mỗi lỗi một dòng trong `audit_log_r2.csv` (mẫu `templates/audit_log_r2.csv`), ghi đủ `frame, box_id, class, tac_gia, nguoi_kiem, luot, ma_loi, muc, da_sua, nguon_loi, ghi_chu, co_bi_script_co`. Chỉ áp dụng các thay đổi đã được duyệt trong [cr_form.csv](cr_form.csv).

---

## Changelog (v0 → v1)

| Mã CR chờ duyệt | Rule ID | Thay đổi từ v0 sang v1 | Căn cứ số liệu Vòng 1 |
| --- | --- | --- | --- |
| `CR-01` | `[R-BFTS-01]` | Bổ sung kiểm tra vật che hạ tầng (lan can, xe trước) và đối chiếu 2 camera | Vòng 1 có 13 lỗi `E8 nhẹ` (5 ca sót trên `L1/s02f15`, `s03f07`) |
| `CR-02` | `[R-BFTS-03]` | Bắt buộc kiểm cực đầu/đuôi trên camera cho cờ `R_AXIS` và xe `l ≥ 1,4×w` | Vòng 1 có 4 ca `E1 nặng` ngược đầu 180° (`L1`, `L5`) |
| `CR-03` | `[R-BFTS-04]` | Siết mục tiêu căn đáy khi gán xuống **≤0,20 m** (giữ ngưỡng audit >0,30 m) | `E2` đồng hạng với `E3` (20/92 dòng audit, 83 cờ pre-label), khớp Gold ≤0,20 m |
| `CR-04` | `[R-BFTS-05]` | Làm rõ dấu hiệu van chở hàng (hông kín không cửa sổ / biển vận tải) là `Truck` | Vòng 1 có 4 lỗi `E4 chính` (`L1/s03f07/64`, `s05f43/9772`, `s05f07/40`, `L5/s01f03/2606`) |
| `CR-05` | `[R-BFTS-06]` | Tách tiêu chí tâm & kích thước thành Rule ID riêng, nối với `R_CENTER`/`R_SIZE` | Vòng 1 có 4 `E7 chính` (lệch tới 5,57 m) và 20 `E3 chính`; `R_CENTER` nhiều nhất ở `checks.py` |
| `CR-06` | `[R-BFTS-02]` | Thêm bước quét camera+LiDAR ≤30 m ở lượt T và rà `R_PTS`/`R_DUPLICATE` | Vòng 1 có 19 `E6 chính` (hộp ma) và 8 `E5` (6 `E5 nặng` ≤30 m) |

## Rà soát của M1 trước khi chốt v1

M1 thống nhất đề xuất áp dụng cả 6 CR với các điểm làm rõ dưới đây. Bảng CR giữ trạng thái chờ duyệt để Coach/LC xác nhận theo [đề lab](../docs/lab-day24.html). M2 dùng kết quả duyệt chính thức để chốt bản v1.

- **CR-01 và CR-02:** Đối chiếu hai camera khi có góc nhìn hữu ích. Dùng dấu hiệu đầu/đuôi trên ảnh để xác nhận yaw. Nếu ảnh bị che hoặc chưa phân biệt được, ghi ca cần phân xử.
- **CR-03:** Dùng 0,20 m làm mục tiêu khi xác định được nền tại vị trí xe. Ngưỡng ghi E2 vẫn là sai lệch trên 0,30 m.
- **CR-04:** Biển quảng cáo chỉ là dấu hiệu phụ. Phân Car/Truck dựa vào cấu hình thân xe và bằng chứng về khoang hàng hoặc khoang hành khách.
- **CR-05:** Dùng `R_CENTER` và `R_SIZE` để chọn ca cần kiểm. Chỉ dời tâm hoặc sửa kích thước khi thấy đủ biên vật. BEV-IoU cần hộp tham chiếu, nên chỉ tính khi có dữ liệu đối chiếu.
- **CR-06:** Ưu tiên quét vùng ≤30 m, tiếp tục kiểm đến 50 m theo phạm vi lab. Chỉ xóa hộp khi xác nhận là hộp ma hoặc là bản trùng của cùng vật.

**Ca L5/s03f52/2534.** Cam05 và cam06 cho thấy dải cây che thân dưới xe. Lát cắt LiDAR thiếu điểm mặt đường ngay dưới xe. Đáy hộp ở khoảng −1,78 m, còn mức nền −1,06 m được ước lượng từ các điểm xung quanh. Chênh lệch 0,72 m chưa đủ để xác nhận E2, nên giữ nguyên hình học và `occluded=1`. Ca nghi E2 được ghi chờ phân xử theo R-BFTS-04 trong audit L5 K2 và nằm ngoài 20 dòng E2 của audit tổng hợp vòng 1. Audit tổng hợp ghi E8 của lượt K1 cho hộp này vì K1 đã bật cờ che khuất.
