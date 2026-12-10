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

## Đo với audit · Vòng 1

Đo bằng `scripts/script_eval.py` trên đầy đủ **10 snapshot trước lượt kiểm** (`r1_L1..L5_T.csv` cho lượt 2 và `r1_L1..L5_K1.csv` cho lượt 3) so với `ket-qua/audit_log_r1.csv` (**92 dòng lỗi**, nguồn JSON: [script_eval_r1.json](script_eval_r1.json)):

- **Tổng hợp Vòng 1:** `84` lỗi đối chiếu được với snapshot (còn `8` lỗi `E5` nằm ngoài mẫu do vật thiếu chưa có `box_id` trong snapshot), `289` cờ duy nhất, `14` cờ khớp audit.
  - **Recall tổng:** `14/84 = 0,167` (**16,7%**).
  - **Precision tối thiểu tổng:** `14/289 = 0,048` (**4,8%**) — đây là cận dưới vì các cờ `khop_audit=0` có thể chứa lỗi người kiểm bỏ sót; đã mở ảnh BEV cục bộ bằng `scripts/bev_viz.py` trước khi phân loại cờ nhầm.

### Kết quả theo mã lỗi (kèm tử số / mẫu số)

| Mã lỗi | Lỗi audit đối chiếu được | Số cờ | Khớp | Recall | Precision tối thiểu | Ghi chú & lý do `null` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | 4 | 14 | 1 | `1/4` (`0,250`) | `1/14` (`0,071`) | `R_AXIS` chỉ đo lệch trục 30°–90°, không phân biệt ngược đầu 180° nếu thiếu camera |
| `E2` | 20 | 54 | 12 | `12/20` (`0,600`) | `12/54` (`0,222`) | Mã lỗi script bắt tốt nhất |
| `E3` | 20 | 14 | 1 | `1/20` (`0,050`) | `1/14` (`0,071`) | Nhiều hộp lệch >15% so với thân xe thật nhưng vẫn nằm trong dải rộng của lớp Bảng 4.3 |
| `E4` | 4 | 0 | 0 | `0/4` (`0,000`) | `null` (`0/0`) | Mẫu số bằng 0: `checks.py` không có luật phân lớp từ ảnh camera |
| `E6` | 19 | 0 | 0 | `0/19` (`0,000`) | `null` (`0/0`) | Mẫu số bằng 0: `R_PTS` và `R_DUPLICATE` ra 0 cờ trên 10 snapshot sau lượt T |
| `E7` | 4 | 207 | 0 | `0/4` (`0,000`) | `0/207` (`0,000`) | `R_CENTER` phát cờ nhiều do LiDAR chỉ quét dày một mặt xe gần cảm biến |
| `E8` | 13 | 0 | 0 | `0/13` (`0,000`) | `null` (`0/0`) | Mẫu số bằng 0: kiểm cờ `occluded` cần đối chiếu camera, script không tự gắn cờ |
| **Tổng** | **84** *(+8 `E5` ngoài mẫu)* | **289** | **14** | **`14/84` (`0,167`)** | **`14/289` (`0,048`)** | `E5` không có `box_id` trong snapshot nên tách ngoài mẫu đối chiếu |

### Kết quả theo từng luật (6 luật)

| Luật | Mã lỗi | Số cờ | Khớp audit | Precision tối thiểu | Nhận xét hiệu quả |
| --- | --- | ---: | ---: | ---: | --- |
| `R_DAY` | `E2` | 54 | 12 | `12/54` (`0,222`) | **Bắt tốt nhất** (Recall `12/20 = 60,0%`); cờ nhầm chủ yếu khi dải cây/hạ tầng che mặt đường làm ước lượng `ground_z` bị cao giả |
| `R_SIZE` | `E3` | 14 | 1 | `1/14` (`0,071`) | Bắt trúng ca vượt hẳn dải lớp (`Bus` quá ngắn/rộng), nhưng bỏ sót ca nhỏ/lớn cục bộ còn nằm trong dải chung của lớp |
| `R_AXIS` | `E1` | 14 | 1 | `1/14` (`0,071`) | Hỗ trợ tốt cho lệch trục >30° và buộc người kiểm đối chiếu camera cực đầu/đuôi |
| `R_CENTER` | `E7` | 207 | 0 | `0/207` (`0,000`) | Chiếm **71,6% tổng số cờ** (`207/289`); nhạy quá mức với phân bố điểm không đối xứng khi xe chỉ lộ 1–2 mặt gần LiDAR |
| `R_PTS` | `E6` | 0 | 0 | `null` (`0/0`) | Mẫu số bằng 0 trên bản sau lượt T; 19 hộp ma trong audit đều có ≥5 điểm (điểm đất hoặc vùng quanh xe ego) |
| `R_DUPLICATE` | `E6` | 0 | 0 | `null` (`0/0`) | Mẫu số bằng 0 vì tác giả lượt T đã lọc hộp chồng lấp; giữ làm hàng rào bảo vệ cổng QC Vòng 2 |

### Ví dụ cờ đúng (`khop_audit=1`) và cờ nhầm (`khop_audit=0`, đã mở BEV xác minh)

**3 ví dụ cờ đúng (đối chiếu `audit_log_r1.csv`):**
1. **`r1_L3_T.csv · s02f24 · id=7966` (`Car`) — `R_DAY` (`E2`):** Đáy hộp ban đầu lơ lửng `+0,50 m` trên nền ước lượng (vượt ngưỡng `0,30 m`). K1 (`M4`) đối chiếu Side/Front xác nhận `E2 chính` và hạ đáy về `+0,09 m`. *(Tương tự trên `r1_L4_K1.csv · s01f54 · id=4048`, `Cyclist`: đáy `−1,74 m` thấp hơn nền cạnh xe `0,40 m`, K2 `M1` xác nhận và đưa đáy về `−1,34 m`.)*
2. **`r1_L3_T.csv · s05f39 · id=8111` (`Bus`) — `R_SIZE` (`E3`):** Hộp `Bus` có kích thước `6,58 × 4,59 × 2,96 m`, vượt ngoài dải tham chiếu của lớp `Bus` (`l` quá ngắn, `w` quá rộng). K1 (`M4`) xác nhận `E3 chính` và chỉnh lại thành `12,78 × 2,99 × 2,96 m`.
3. **`r1_L5_T.csv · s05f50 · id=2599` (`Car`) — `R_AXIS` (`E1`):** Luật gắn cờ `E1` do lệch trục cụm điểm; K1 (`M1`) kiểm `cam09` xác nhận đầu xe trắng ở trái, đuôi ở phải nhưng mũi hộp ban đầu chỉ về đuôi (`E1 nặng`) và xoay lại `180°`.

**2 ví dụ cờ nhầm (đã dựng BEV + nhìn ngang bằng `scripts/bev_viz.py`):**
1. **`r1_L3_T.csv · s01f29 · id=7893` (`Car`) — `R_CENTER` (`E7`, cờ nhầm):** Xe cách cảm biến `7,2 m` có `1732` điểm, kích thước `4,48 × 1,84 × 1,47 m`. Ảnh BEV và góc nhìn ngang cho thấy khung cuboid ôm sát toàn bộ mũi, đuôi, nóc và mặt đường (`−1,76 m`), nhưng do LiDAR chiếu dày vào phần đầu/hông phải hướng về cảm biến và khuất góc sau trái, trung điểm phân vị 5–95% bị kéo lệch `+0,58 m` dọc trục dài (`span_u = 3,10/4,48 m`), kích hoạt cờ nhầm `R_CENTER`.
2. **`r1_L5_T.csv · s03f52 · id=2534` (`Car`) — `R_DAY` (`E2`, cờ nhầm do vật che nền):** Xe cách cảm biến `11,0 m` có `584` điểm, đáy hộp ở `−1,78 m`. Ảnh BEV, góc nhìn ngang và đối chiếu `cam05`/`cam06` cho thấy dải cây xanh sát đường (`x ≈ 5,5–7,8 m`) che toàn bộ phần thân dưới và mặt đường dưới xe; vòng lấy mẫu nền quanh hộp bốc nhầm điểm tán cây ở `−1,06 m` tạo độ lệch giả `−0,72 m`. Ca này được giữ hình học và bật `occluded=1` (`E8` ở lượt K1).

### Kết luận & Kế hoạch dùng làm Cổng QC Vòng 2

- **Luật ưu tiên hành động mạnh ở Cổng QC Vòng 2:** `R_DAY`, `R_SIZE`, `R_AXIS`, `R_PTS`, `R_DUPLICATE` — mọi cờ ở nhóm luật này bắt buộc xác minh trực tiếp trên Side/Front/Top và camera trước khi chuyền lượt.
- **Cách dùng `R_CENTER` ở Vòng 2:** Dùng để sàng lọc ca lệch tâm rõ (đặc biệt khi thấy đủ biên vật trên Top), nhưng không dời tâm cơ học theo trung điểm nếu góc quét LiDAR chỉ lộ một mặt xe — ghi rõ lý do giữ lại vào cột `ghi_chu` và `co_bi_script_co` của `audit_log_r2.csv`.
- **Đo lại Vòng 2:** Đã chạy lại `scripts/script_eval.py --round 2 --schedule ket-qua/schedule_r2.csv` trên đủ 10 snapshot `_T/_K1` và `audit_log_r2.csv` (kết quả chi tiết ở mục dưới).

## Đo với audit · Vòng 2

Đo bằng `scripts/script_eval.py` trên đầy đủ **10 snapshot trước lượt kiểm Vòng 2** (`r2_L1..L5_T.csv` cho lượt 2 và `r2_L1..L5_K1.csv` cho lượt 3) so với `ket-qua/audit_log_r2.csv` (**21 dòng lỗi lượt kiểm K1/K2**, nguồn JSON: [script_eval_r2.json](script_eval_r2.json)). *(Ghi chú: `audit_log_r2.csv` giữ đúng 21 dòng lượt kiểm K1/K2 ở `luot=2, 3` để khớp chuẩn đối chiếu của `script_eval.py`; ca tác giả tự sửa `L2/s01f55/9513` ở `luot=1` được lưu riêng tại [audit/r2_L2_T.csv](audit/r2_L2_T.csv) và [audit/r2_L2_T_qc.md](audit/r2_L2_T_qc.md).)*

- **Tổng hợp Vòng 2:** `21` lỗi đối chiếu được với snapshot (`0` lỗi ngoài mẫu), `206` cờ duy nhất, `3` cờ khớp audit (`r2_L2_T.csv · s01f55 · 9677` `R_DAY/E2`, `r2_L2_T.csv · s05f38 · 9684` `R_SIZE/E3`, `r2_L3_K1.csv · s02f24 · 7963` `R_DAY/E2`).
  - **Recall tổng:** `3/21 = 0,143` (**14,3%**).
  - **Precision tối thiểu tổng:** `3/206 = 0,015` (**1,5%**) — đây là cận dưới vì `179/206` cờ là `R_CENTER` do quét 1 mặt xe (nhiều ca đã được giữ có căn cứ sau khi soi camera/BEV).

### Kết quả theo mã lỗi · Vòng 2 (kèm tử số / mẫu số)

| Mã lỗi | Lỗi audit đối chiếu được | Số cờ | Khớp | Recall | Precision tối thiểu | Ghi chú & lý do `null` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | 2 | 6 | 0 | `0/2` (`0,000`) | `0/6` (`0,000`) | Hai ca thật (`8030`, `2586`) đều là ngược đầu 180° nên đồng trục với cụm điểm, bắt qua camera |
| `E2` | 2 | 16 | 2 | `2/2` (`1,000`) | `2/16` (`0,125`) | Bắt trọn 2/2 ca đáy xác nhận sửa (`9677`, `7963`); các cờ còn lại chủ yếu là ca cây che nền chờ phân xử |
| `E3` | 1 | 5 | 1 | `1/1` (`1,000`) | `1/5` (`0,200`) | Bắt trúng ca `s05f38/9684` vượt bề rộng chuẩn |
| `E6` | 1 | 0 | 0 | `0/1` (`0,000`) | `null` (`0/0`) | Mẫu số bằng 0: `R_PTS`/`R_DUPLICATE` ra 0 cờ vì hộp ma `9508` nằm trong tán cây nên có ≥5 điểm |
| `E7` | 0 | 179 | 0 | `null` (`0/0`) | `0/179` (`0,000`) | Mẫu số recall bằng 0: không có lỗi E7 mới trong audit vòng 2; 179 cờ đều do LiDAR chỉ quét dày một mặt xe |
| `E8` | 15 | 0 | 0 | `0/15` (`0,000`) | `null` (`0/0`) | Mẫu số precision bằng 0: `checks.py` không đọc ảnh camera nên không gắn cờ che khuất |
| **Tổng** | **21** | **206** | **3** | **`3/21` (`0,143`)** | **`3/206` (`0,015`)** | Không có `E4`, `E5` trong audit vòng 2 |

### Kết quả theo từng luật · Vòng 2 (6 luật)

| Luật | Mã lỗi | Số cờ | Khớp audit | Precision tối thiểu | Nhận xét hiệu quả Vòng 2 |
| --- | --- | ---: | ---: | ---: | --- |
| `R_DAY` | `E2` | 16 | 2 | `2/16` (`0,125`) | Recall `2/2 = 100,0%`; số cờ giảm mạnh từ 54 xuống 16 nhờ tác giả căn đáy trước khi chuyền |
| `R_SIZE` | `E3` | 5 | 1 | `1/5` (`0,200`) | Recall `1/1 = 100,0%`; số cờ giảm từ 14 xuống 5 |
| `R_AXIS` | `E1` | 6 | 0 | `0/6` (`0,000`) | Số cờ giảm từ 14 xuống 6; không phát hiện được ca ngược đầu 180° thuần túy nếu không xem camera |
| `R_CENTER` | `E7` | 179 | 0 | `0/179` (`0,000`) | Chiếm **86,9% tổng số cờ** (`179/206`) do quét LiDAR một mặt xe |
| `R_PTS` | `E6` | 0 | 0 | `null` (`0/0`) | Mẫu số bằng 0: không còn hộp <5 điểm trên các bản trước lượt kiểm |
| `R_DUPLICATE` | `E6` | 0 | 0 | `null` (`0/0`) | Mẫu số bằng 0: không còn hộp trùng lắp trong vòng 2 |

### So sánh Vòng 1 vs Vòng 2

- Nhờ áp dụng guideline v1 và cổng QC `checks.py` trước khi chuyền lượt, tổng số lỗi kiểm chéo trên `audit_log` giảm **77,2%** (từ **92** dòng ở Vòng 1 xuống **21** dòng ở Vòng 2, trong đó `15/21` dòng Vòng 2 là bật bổ sung cờ che khuất `E8`), đồng thời lỗi còn tồn sau K1 giảm từ **17** xuống **4** (`audit_report_r1.json` → `audit_report_r2.json`).
- Tổng số cờ trên 10 snapshot trước lượt kiểm giảm **28,7%** (từ **289** xuống **206** cờ); các luật ưu tiên hành động mạnh giảm sâu: `R_DAY` **−70,4%** (54 → 16), `R_SIZE` **−64,3%** (14 → 5), `R_AXIS` **−57,1%** (14 → 6).
- Hai luật `R_DAY` và `R_SIZE` đạt **100% recall** (`2/2` và `1/1`) đối với các lỗi hình học tương ứng còn sót lại ở Vòng 2, trong khi `R_CENTER` tiếp tục chiếm đa số cờ nhầm (`179/206 = 86,9%`) nên đã được hướng dẫn giữ nguyên hình học khi thiếu biên mặt sau.

Để chạy lại bộ kiểm tra toàn bộ hồ sơ hiện có, chạy từ thư mục gốc repo. Công cụ ghi cờ và báo cáo máy vào `local/bfts_review/`, rồi chạy checkpoint nộp bài. Khi một vòng có đủ snapshot và audit, công cụ tính thêm bảng precision/recall và báo cáo audit của vòng đó.

```powershell
python -X utf8 scripts/bfts_review.py --data-vf "DUONG_DAN_DATA_VF"
```
