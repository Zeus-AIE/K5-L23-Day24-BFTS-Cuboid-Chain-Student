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
