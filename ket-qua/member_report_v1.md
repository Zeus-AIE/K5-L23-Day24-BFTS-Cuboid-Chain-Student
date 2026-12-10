# Tự đánh giá vòng 2 · BFTS

## M1 · Lã Thái Hòa

Ở lượt tác giả L1 vòng 2, tôi nhận bản `r1_L1_K2.csv` (73 hộp trên 6 frame), chạy cổng QC `checks.py` và đối chiếu ảnh camera cùng lát cắt LiDAR cho toàn bộ các ca ưu tiên theo guideline v1: giữ hướng các ca `R_AXIS` (`82`, `66`, `55`), giữ kích thước 2 xe tải `R_SIZE` (`55`, `40`) do phần sau thưa điểm, chuyển ca `R_DAY` (`s05f07/32`) và 16 ca `R_CENTER` (lệch phân bố do quét một mặt) cho K1 (`M3`) đối chiếu thêm. [QC L1 lượt tác giả](audit/r2_L1_T_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Số cờ script trên 10 cuboid ở lượt tác giả L1 | 4,47 (38/85) | ≤ 3,50 | 3,01 (22/73) |

Hai vòng đo trên cùng 6 frame L1, cùng Data-VF và cùng bộ luật `checks.py`. Chỉ số giảm **1,46** cờ trên 10 hộp (**−32,7%**) và **đạt 100% mục tiêu** (`≤ 3,50`). Khác biệt về mẫu số (`85 → 73` hộp) là do K1 vòng 1 (`M2`) đã lọc bỏ 14 hộp ma và thêm 2 vật thiếu hộp trong quá trình chuẩn hóa vòng 1; bản `r2_L1_T.csv` kế thừa trạng thái hình học sau K2 vòng 1 với 22 cờ còn mở (`3 R_AXIS`, `1 R_DAY`, `2 R_SIZE`, `16 R_CENTER`).

Ở lượt K1 của L4 vòng 2, tôi kiểm `r2_L4_T.csv` (87 hộp trên 6 frame), đối chiếu camera và lát cắt Side cho các ca `R_CENTER` tiêu biểu (`s01f54/4036`, `s04f59/4112`, `s05f44/4158`) và giữ nguyên hình học chuyển K2 (`M5`). Ở lượt K2 của L5 vòng 2, tôi kiểm `r2_L5_K1.csv` (77 hộp), đối chiếu `cam05`/`cam09` để xoay lại `180°` hướng đầu xe `s05f03/2586`, và chuyển ca nghi `R_DAY` (`s03f52/2534` bị cây che nền) vào diện chờ phân xử QC5. [QC L4 K1](audit/r2_L4_K1_qc.md) · [QC L5 K2](audit/r2_L5_K2_qc.md)

## M2 · Phan Lê Hoàng Phúc

Ở lượt tác giả L2, tôi đối chiếu ảnh camera và lát cắt LiDAR theo guideline v1. Tôi nâng đáy Cyclist `s01f55/9513` khoảng 0,30 m, giữ mặt trên và đủ 148 điểm trong hộp. Cờ `R_DAY` của hộp này hết sau khi chạy lại QC. Tôi bàn giao 61 hộp trên 6 frame cùng danh sách cờ còn mở. [QC L2 lượt tác giả](audit/r2_L2_T_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Cờ script trên 10 cuboid ở lượt tác giả L2 | 3,81 (24/63) | ≤ 2,50 | 3,28 (20/61) |

Hai vòng dùng cùng 6 frame L2, cùng Data-VF và cùng bộ luật `checks.py`. So với lượt tác giả vòng 1, chỉ số giảm 0,53 cờ trên 10 hộp (13,9%) và còn cao hơn mục tiêu 0,78 cờ trên 10 hộp. Bản K2 vòng 1 có 21 cờ trên 61 hộp trước lượt T vòng 2. Sau lượt M4 và M3, bản K2 vòng 2 còn 12 cờ trên 60 hộp. Kết quả K2 phản ánh công việc của cả chuỗi kiểm. [QC L2 lượt K2](audit/r2_L2_K2_qc.md)

Ở L5 K1, tôi bật cờ che khuất cho 3 hộp có lan can che bánh hoặc thân dưới trên cam05/cam06 rồi bàn giao cho M1. Ở L1 K2, tôi giữ 73 hộp và ghi lại trường hợp đáy `s05f07/32` cần phân xử vì chưa thấy nền ngay dưới xe. [QC L5 K1](audit/r2_L5_K1_qc.md) · [QC L1 K2](audit/r2_L1_K2_qc.md)

## M3 · Nguyễn Thế Phách

Ở lượt tác giả L3, tôi đối chiếu ảnh camera cùng frame và BEV, xác nhận và sửa 10 cờ che khuất. Hai vòng dùng cùng 6 frame, cùng cách tính và cùng bộ kiểm tra. [QC L3 vòng 2](audit/r2_L3_T_qc.md)

Ở lượt K2 của L2 vòng 2, tôi nhận bản K1 từ M4, rà ảnh chiếu camera và BEV, giữ 60 cuboid trên 6 frame và không xác nhận lỗi mới. Bản K2 còn 12 cờ (2,00 cờ/10 hộp). Ca `s03f25/9516` vẫn chờ phân xử vì cây che phần dưới và không có điểm LiDAR đủ gần đáy để xác định mặt đường; tôi giữ nguyên hình học và bàn giao M1 (Lã Thái Hòa, phụ trách nghiệm thu QC5) quyết định. [QC L2 K2 vòng 2](audit/r2_L2_K2_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Cờ script trên 10 cuboid ở lượt tác giả L3 | 4,72 (25/53) | ≤ 3,00 | 3,02 (16/53) |

Chỉ số giảm 36% so với vòng 1 và cao hơn mục tiêu 0,02 cờ trên 10 hộp. Riêng trong vòng 2, số cờ giảm từ 21 xuống 16 sau lượt tác giả vì script bỏ qua phép đo trục và tâm trên các hộp vừa xác nhận che khuất. Tôi giữ hình học vì phần vật bị che và các cờ còn mở cần được người kiểm đối chiếu thêm.

## M4 · Trịnh Đức Mạnh

Ở lượt tác giả L4 vòng 2, tôi kiểm lát cắt Top/Side/Front trên Data-VF cho toàn bộ 11 cờ ưu tiên (`7 R_DAY`, `4 R_SIZE`), hạ/nâng đáy 7 hộp về sát nền `|dz| ≤ 0,16 m` và thu chiều rộng 4 xe tải ôm sát mặt xe. Hai vòng dùng cùng 6 frame L4, cùng cách tính và cùng bộ luật `checks.py`. [QC L4 vòng 2](audit/r2_L4_T_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Cờ script trên 10 cuboid ở lượt tác giả L4 | 4,71 (41/87) | ≤ 3,00 | 2,99 (26/87) |

Chỉ số giảm **36,5%** so với vòng 1 và **đạt 100% mục tiêu** (`(2,99 − 4,71) / (3,00 − 4,71) = 1,00`). Toàn bộ 11 cờ `R_DAY` và `R_SIZE` đã về `0`; 26 cờ còn mở đều là `R_CENTER` trên mặt xe quay về cảm biến, giữ nguyên tâm và chuyển K1 (`M1`) đối chiếu thêm trên camera. Ở lượt K1 của L2 vòng 2, tôi kiểm 61 hộp bằng ảnh chiếu camera + LiDAR, xóa 1 hộp ma (`s01f55/9508`), sửa 2 hộp (`9677`, `9684`) và bật `occluded` cho 7 hộp, giảm cờ từ `3,28` xuống `2,00` cờ/10 hộp. [Audit L2 K1](audit/r2_L2_K1.csv)

## M5 · Nguyễn Huy Vượng

Ở lượt tác giả L5 vòng 2, tôi nhận bản `r1_L5_K2.csv` (77 hộp), chạy cổng QC `checks.py` và rà các cờ còn mở theo guideline v1. Ở lượt K1 của L3 vòng 2, tôi rà `r2_L3_T.csv` (53 hộp, 16 cờ) và ghi rõ lý do giữ/chờ phân xử cho 4 cờ đáy và 12 cờ tâm để bàn giao K2 (`M4`). [QC L5 vòng 2](audit/r2_L5_T_qc.md) · [QC L3 K1 vòng 2](audit/r2_L3_K1_qc.md)

| Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 |
| --- | ---: | ---: | ---: |
| Cờ script trên 10 cuboid ở lượt tác giả L5 | 3,51 (26/74) | ≤ 2,50 | 3,12 (24/77) |

Hai vòng đo trên cùng 6 frame L5, cùng Data-VF và cùng bộ luật `checks.py`. Chỉ số giảm từ 3,51 xuống 3,12 cờ/10 hộp (đạt 38,6% khoảng tiến tới mục tiêu ≤ 2,50), trong đó đã không còn cờ `R_AXIS`, `R_SIZE`, `R_PTS`, `R_DUPLICATE`; 1 cờ `R_DAY` (`s03f52/2534` bị dải cây che thân dưới) và 23 cờ `R_CENTER` (lệch phân bố điểm do quét 1 mặt) được giữ lại có ghi chú để K1 (`M2`) rà tiếp.

## Tổng hợp mức đạt mục tiêu cải thiện · Cả nhóm

Tính theo công thức rubric `(số vòng 2 − số vòng 1) / (mục tiêu − số vòng 1)` giới hạn trong `[0, 1]`, đo trên cùng 6 frame phần việc tác giả, cùng Data-VF và cùng bộ 6 luật `checks.py`:

| Thành viên | Chỉ số kiểm tra (lượt tác giả) | Vòng 1 | Mục tiêu | Vòng 2 | Tỷ lệ đạt mục tiêu |
| --- | --- | ---: | ---: | ---: | ---: |
| `M1` · Lã Thái Hòa | Cờ script / 10 cuboid (L1) | 4,47 (`38/85`) | ≤ 3,50 | 3,01 (`22/73`) | **1,000** (`100,0%`) |
| `M2` · Phan Lê Hoàng Phúc | Cờ script / 10 cuboid (L2) | 3,81 (`24/63`) | ≤ 2,50 | 3,28 (`20/61`) | **0,405** (`40,5%`) |
| `M3` · Nguyễn Thế Phách | Cờ script / 10 cuboid (L3) | 4,72 (`25/53`) | ≤ 3,00 | 3,02 (`16/53`) | **0,988** (`98,8%`) |
| `M4` · Trịnh Đức Mạnh | Cờ script / 10 cuboid (L4) | 4,71 (`41/87`) | ≤ 3,00 | 2,99 (`26/87`) | **1,000** (`100,0%`) |
| `M5` · Nguyễn Huy Vượng | Cờ script / 10 cuboid (L5) | 3,51 (`26/74`) | ≤ 2,50 | 3,12 (`24/77`) | **0,386** (`38,6%`) |
| **Trung bình nhóm** | **5/5 thành viên hoàn thành đo 2 vòng** | **4,24** | — | **3,08** | **0,756** (**75,6%** · `5,29/7,00` điểm) |

### Kết luận rút ra ở quy mô nhóm

1. Áp dụng guideline v1 và cổng QC trước mỗi lượt đã kéo mật độ cờ trung bình ở lượt tác giả từ **4,24** xuống **3,08 cờ/10 hộp** (**−27,4%**); tỷ lệ đạt mục tiêu trung bình của cả 5 thành viên là **75,6%** (`5,29/7` điểm theo thang rubric).
2. Trên toàn bộ 10 snapshot trước lượt kiểm (`_T` và `_K1`), tổng số cờ giảm **28,7%** (`289 → 206` cờ), nổi bật là nhóm luật hình học `R_DAY` giảm **70,4%** (`54 → 16`), `R_SIZE` giảm **64,3%** (`14 → 5`) và `R_AXIS` giảm **57,1%** (`14 → 6`).
3. Tổng số dòng lỗi ghi nhận trên nhật ký kiểm chéo giảm **77,2%** (`92` dòng ở `audit_log_r1.csv` xuống `21` dòng ở `audit_log_r2.csv`), lỗi còn tồn sau lượt K1 giảm từ **17** xuống **4** (`audit_report_r1.json` → `audit_report_r2.json`), trong đó `15/21` dòng Vòng 2 là bổ sung cờ che khuất `E8` sau khi đối chiếu camera.
