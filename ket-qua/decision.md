# Phiếu QC 5 · Quyết định nghiệm thu lô BFTS

## Thông tin lô đã khóa

| Trường | Giá trị |
| --- | --- |
| **Mã lô và nhóm** | `DAY24-BFTS-23A` · Nhóm **BFTS** (Lớp `23A`) |
| **Task/job và nguồn manifest** | 5 phần việc `L1–L5` (30 frame tự lấy mẫu từ Data-VF theo `SEED=20261210`, `SHA256=7b369085...16e3b8`, xem [session.md](session.md)) |
| **Mốc commit bộ snapshot v1** | `842da9ae15b7e676f31dd0ee549cf3e68f4b1429` (khóa 5 bản `r2_L1..L5_K2.csv`, tổng **350** cuboid trong 50 m trên 30 frame) |
| **Phiên bản guideline** | [guideline_v1.md](guideline_v1.md) |
| **Người ký và thời điểm** | `M1` · Lã Thái Hòa (Lead / phụ trách QC5) · `2026-12-10` |
| **Đối chiếu phạm vi & nhật ký** | Đã đối chiếu đúng bộ v1 và phạm vi 50 m; hai CSV ([qc5.csv](qc5.csv), [qc5-frames.csv](qc5-frames.csv)) khớp phạm vi, không trùng và có bằng chứng theo luật |

---

## Quyết định cuối cùng: **REWORK**

> **Kết luận theo [Phiếu QC 5](../docs/qc5.html):** **`Rework · Đã xác minh lỗi nặng trong phạm vi.`**
> - **Tỷ lệ lỗi chính trong mẫu 60 cuboid:** `3/60` (`5,0%`, khoảng tin cậy Wilson 95%: `1,7–13,7%`).
> - **Lỗi nặng trong mẫu 60 cuboid:** `1` (`QC48`: `L4/s04f59/4107` · `E4 nặng`).
> - **Frame có E5 xác minh:** `2/6` frame đã quét (`2` `E5 nặng` ≤ 30 m tại `F01` và `F06a`; `1` `E5 chính` > 30–50 m tại `F06b`).

Theo thứ tự quy tắc quyết định QC5 (`docs/qc5.html` và mục 8.5 hướng dẫn lab), sự hiện diện của **bất kỳ lỗi nặng đã xác minh nào trong mẫu** hoặc **một lỗi E5 nặng đã xác minh ở lượt quét frame** đều buộc trả lô về **Rework**, kể cả khi tỷ lệ lỗi chính trong mẫu chưa vượt ngưỡng 5%.

---

## 1. Kết quả mẫu cuboid ([qc5.csv](qc5.csv))

- **Cơ cấu mẫu ngẫu nhiên (`QC01`–`QC60`, `SEED=20261210`):** **60** cuboid duy nhất trong 50 m, chia đều **12 hộp mỗi phần việc** (`minPart = 12 ≥ 10`), đã bao gồm lớp `Truck` (`QC01`, `QC07`, `QC09`) và các hộp dải trên `30–50 m` ở cả 5 phần việc. *(Ghi chú: chưa nhận danh sách frame khó từ Coach nên cột frame bẫy ghi `0`.)*
- **Tổng hợp mẫu 60 hộp (`52 đạt + 1 nặng + 3 chính + 3 nhẹ + 1 chờ phân xử = 60`):**

| Mức độ | Số hộp | Tỷ lệ trên 60 mẫu | Chi tiết ca xác minh & bằng chứng |
| --- | ---: | ---: | --- |
| **Đạt** | 52 | 86,7% | Khớp camera, LiDAR, hướng đầu, đáy và kích thước theo `guideline_v1.md` |
| **Nặng** | **1** | 1,7% | **`QC48` (`L4/s04f59/4107`, `34,77 m`):** `E4 nặng` (`R-BFTS-05`) — hộp `Car` (`3,61×1,65×1,50 m`) trùm lên 1 `Cyclist` đi xe máy và 1 người đi bộ đẩy xe hàng (`cam01`, `cam03`) |
| **Chính** | **3** | **5,0%** | • **`QC04` (`L1/s05f43/14`, `35,26 m`):** `E4 chính` (`R-BFTS-05`) — xe tải thùng xanh có thùng hàng rời (`cam07`), gán nhầm `Car` và hộp cắt ngắn thùng sau (`l = 4,88 m`)<br>• **`QC07` (`L1/s05f07/40`, `16,99 m`):** `E3 chính` (`R-BFTS-06`) — `Truck` rộng `3,16 m` vượt ngưỡng `R_SIZE` (`2,99 m`), biên hộp thừa ngoài gương trên `cam09`/Front<br>• **`QC09` (`L1/s05f00/55`, `10,16 m`):** `E3 chính` (`R-BFTS-06`) — `Truck` rộng `3,11 m` vượt ngưỡng `R_SIZE` (`2,99 m`, `pt_span_v = 2,96 m`), biên hộp thừa ra mặt đường trên `cam09` |
| **Nhẹ** | 3 | 5,0% | **`QC15` (`L2/s01f55/9492`)**, **`QC20` (`L2/s01f55/9504`)**, **`QC51` (`L5/s04f16/2543`)**: `E8 nhẹ` (`R-BFTS-01`) — bị xe trước che phần lớn thân xe trên `cam01`/`cam03` nhưng đang để `occluded=0` |
| **Chờ phân xử** | 1 | 1,7% | **`QC32` (`L3/s01f29/7904`, `26,08 m`):** nghi `E2` thiếu nền tin cậy dưới xe (tính riêng ở bảng phân xử dưới) |

---

## 2. Phân xử 6 ca nghi E2 (bao gồm bàn giao L2/s03f25/9516)

Ngoài `QC32` nằm trong mẫu 60 hộp, có **5 hộp bổ sung ngoài mẫu ngẫu nhiên (`QC61`–`QC65`)** được đưa vào kiểm theo audit để M1 phân xử. Kết luận đối chiếu Side/Front và camera:

| QC ID | Phần / Frame / Box | Floor / `ground_z` | Bằng chứng quan sát & kết luận phân xử của M1 | Trạng thái |
| --- | --- | ---: | --- | --- |
| `QC32` | `L3/s01f29/7904` | `−1,56` / `−0,93 m` | `cam08`/`cam09` thấy xe trắng `7893` và dải cây che thân dưới; vòng nền dính tán cây nên không có điểm mặt đường dưới xe để đo `dz` | `ambiguous_pending=yes` |
| `QC61` | `L1/s05f07/32` | `−1,82` / `−0,47 m` | `cam05`/`cam09` thấy dải cây che phần dưới xe (`141` điểm); mức nền `−0,47 m` lấy nhầm tán cây, thiếu điểm nền dưới xe | `ambiguous_pending=yes` |
| `QC62` | `L2/s03f25/9516` | `−1,78` / `−1,21 m` | *(Ca do M3 bàn giao từ [audit/r2_L2_K2_qc.md](audit/r2_L2_K2_qc.md))*: `cam05`/`cam09` thấy dải cây che phần dưới xe; `45` điểm trong hộp nhưng `0` điểm trong `±0,20 m` quanh đáy hoặc 4 dải sát biên; thiếu căn cứ mặt đường tại vị trí xe | `ambiguous_pending=yes` |
| `QC63` | `L3/s01f29/7896` | `−2,01` / `−1,20 m` | `cam09` thấy dải cây và bó vỉa che bánh xe (`34` điểm); vòng nền dính tán cây và bó vỉa, thiếu điểm nền trực tiếp dưới xe | `ambiguous_pending=yes` |
| `QC64` | `L3/s01f29/8107` | `−1,95` / `−1,46 m` | `cam05`/`cam09` + Front cho thấy vòng nền `−1,46 m` dính dải phân cách nâng cao, trong khi lốp xe tải trên làn đường đi xuống `−1,77 m` (`dz = −0,18 m` so với mép lốp); giữ chờ phân xử do không có mặt đường bên dưới | `ambiguous_pending=yes` |
| `QC65` | `L5/s03f52/2534` | `−1,78` / `−1,06 m` | `cam05`/`cam06` chỉ thấy nóc xe sau dải cây (`584` điểm); mức nền `−1,06 m` dính tán cây, thiếu mặt đường ngay dưới xe | `ambiguous_pending=yes` |

---

## 3. Kết quả quét frame tìm lỗi sót E5 ([qc5-frames.csv](qc5-frames.csv))

Đã quét đủ **6/6 frame** trong danh sách (`≥ 1` frame mỗi phần việc `L1–L5`) bằng cách đối chiếu toàn bộ 7 camera và BEV 50 m:

| Mã | Phần / Frame | Trạng thái | Phát hiện & bằng chứng |
| --- | --- | --- | --- |
| `F01` | `L1/s05f07` | **`co_e5` (`E5 nặng`)** | Phát hiện **1 `Cyclist`** đang đạp xe sau dải cây trên làn xe đạp tại `(25,6; 5,2) m` (**`26,1 m ≤ 30 m`**), cụm LiDAR **`30` điểm** (`0,4 × 0,7 m`, `z = [−2,23, −0,50] m`), thấy rõ trên `cam05` và `cam06`, chưa có hộp trong `r2_L1_K2.csv`. |
| `F02` | `L2/s03f25` | `da_quet` | Đã quét đủ 7 camera + BEV 50 m (`4` hộp v1); các xe đạp vàng/xanh trên vỉa hè sau rào ở `cam07`/`cam08` là xe dựng không người lái nên không tính E5. |
| `F03` | `L3/s01f29` | `da_quet` | Đã quét đủ 7 camera + BEV 50 m (`10` hộp v1); toàn bộ phương tiện trong 50 m đều đã có hộp. |
| `F04` | `L4/s05f17` | `da_quet` | Đã quét đủ 7 camera + BEV 50 m (`14` hộp v1); không phát hiện vật bỏ sót trong 50 m. |
| `F05` | `L5/s03f52` | `da_quet` | Đã quét đủ 7 camera + BEV 50 m (`9` hộp v1, đã gồm `r1-L5-K1-251`); không phát hiện vật bỏ sót trong 50 m. |
| `F06a` | `L5/s04f18` | **`co_e5` (`E5 nặng`)** | Phát hiện **1 `Cyclist`** đội mũ hồng đi xe máy sau rào vàng tại `(19,8; 19,8) m` (**`28,0 m ≤ 30 m`**), **`32` điểm** LiDAR (`0,6 × 1,0 m`), thấy rõ trên `cam05` và `cam09`, chưa có hộp (khác với `r1-L5-K2-cyclist-01` ở `12 m`). |
| `F06b` | `L5/s04f18` | **`co_e5` (`E5 chính`)** | Phát hiện **1 xe van trắng (`Car`)** tại `(25,7; −35,9) m` (**`44,2 m` trong dải `>30–50 m`**), **`34` điểm** LiDAR, thấy rõ trên `cam01` và `cam06`, chưa có hộp trong `r2_L5_K2.csv`. |

---

## 4. Kế hoạch khắc phục sau khi Coach chốt đối chiếu Gold

*(Lưu ý: Bộ snapshot `r2_L1..L5_K2.csv` vẫn được giữ khóa nguyên vẹn tại commit `842da9ae` để phục vụ Coach chấm Gold đúng quy trình.)* Nếu mở lượt Rework sau buổi chấm:
1. Tách riêng và gán lại `QC48` (`L4/s04f59/4107`) từ `Car` thành `Cyclist` (+ kiểm tra `Pedestrian` đi cạnh).
2. Sửa lớp `QC04` (`L1/s05f43/14`) từ `Car` sang `Truck` và kéo dài đủ phần thùng hàng; thu gọn chiều rộng `QC07` (`40`) và `QC09` (`55`) trên `L1` về sát biên thân xe (`≤ 2,6–2,7 m`).
3. Bổ sung 3 hộp còn sót đã xác minh (`F01` Cyclist `26,1 m`, `F06a` Cyclist `28,0 m`, `F06b` Car `44,2 m`) và bật `occluded=1` cho `QC15`, `QC20`, `QC51`.
