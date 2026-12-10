# QC5 · Bàn giao ca chờ phân xử

**Trạng thái hiện tại: HOLD.** Đây là trạng thái tạm thời theo bằng chứng hiện có, không phải quyết định lô đã ký. Quy tắc QC5 yêu cầu Hold khi còn ca chờ phân xử hoặc hồ sơ mẫu/quét chưa hoàn tất.

## Ca cần phân xử

| Phần việc / frame / hộp | Nội dung | Người nhận | Trạng thái |
| --- | --- | --- | --- |
| `L2/s03f25/9516` (`Car`) | Cờ `R_DAY` / nghi E2. Cam05 và cam09 thấy cây che phần dưới xe; có 45 điểm trong dấu chân hộp nhưng không có điểm trong ±0,20 m quanh đáy hoặc ở các dải sát biên. Chưa xác định được mặt đường ngay dưới xe; giữ nguyên đáy, chưa xác nhận lỗi E2. | M1 · Lã Thái Hòa (phụ trách nghiệm thu QC5) | Chờ M1 đối chiếu Side/Front và ghi kết luận hoặc xác nhận chưa đủ bằng chứng. |

Nguồn bàn giao: [QC L2 K2 vòng 2](audit/r2_L2_K2_qc.md). Không tính ca này là lỗi E2 đã xác minh cho đến khi có căn cứ đo được. Sau phân xử, cập nhật kết luận vào hồ sơ QC5 và tính lại quyết định lô.

## Việc còn phải hoàn tất trước quyết định cuối

- M1 ghi kết quả phân xử cho ca trên.
- Hoàn tất và đối chiếu `qc5.csv` (mẫu cuboid) cùng `qc5-frames.csv` (quét frame) theo hạn ngạch và phạm vi của cả nhóm.
- M1 ghi người ký, thời điểm, số liệu QC5 và quyết định cuối sau khi cập nhật các bằng chứng.

## QC5 sampling and scan progress

Đánh giá bộ v1 đã khóa tại commit `842da9ae15b7e676f31dd0ee549cf3e68f4b1429`, gồm 350 hộp trong 50 m trên 30 frame. Tạm giữ lô vì chưa đủ bằng chứng để kết luận chất lượng theo QC5.

- [Mẫu cuboid](qc5.csv) có 60 hộp bốc theo seed `20261210`, mỗi phần L1–L5 có 12 hộp. Danh sách được sắp theo frame và ID trong mỗi phần trước khi bốc. Chọn trước theo seed một Truck/Bus ở L1 và một hộp trên 30 m ở mỗi phần có dải này, rồi bốc đủ 12 hộp trong từng phần. Có thêm 5 hộp kiểm theo audit ngoài mẫu ngẫu nhiên. Sáu hộp nghi E2, gồm một hộp đã trúng mẫu, được đánh dấu chờ phân xử. Các kết quả `dung_sai` đang để trống cho đến khi có bằng chứng đối chiếu từng hộp.
- [Nhật ký quét frame](qc5-frames.csv) đã lên danh sách 6 frame, có ít nhất một frame mỗi phần. Ở `L5/s04f18`, đã đối chiếu một xe hai bánh tại khoảng 12 m với cụm LiDAR chiếu lên cam09. Bản khóa có hộp `r1-L5-K2-cyclist-01` tại vị trí đó. Lượt quét toàn frame vẫn chưa hoàn tất.
- Chưa có danh sách frame khó do Coach chỉ định, nên chưa xác nhận hạn ngạch 6 hộp ở các frame này. Sáu ca nghi E2 trong mẫu và phần bổ sung chưa có điểm nền đáng tin cậy tại vị trí xe. Chưa tính tỷ lệ lỗi chính khi chưa hoàn tất đánh giá từng hộp.

HOLD được rà lại sau khi kiểm đủ mẫu, hoàn tất lượt quét E5 và phân xử các ca còn mở. Nếu phát hiện lỗi nặng trong mẫu hoặc E5 nặng đã xác minh, chuyển sang Rework theo quy tắc QC5.
