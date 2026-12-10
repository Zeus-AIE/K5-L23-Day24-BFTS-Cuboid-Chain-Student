# Guideline v0 · BFTS · Day 24

Áp dụng cho tác giả, K1 và K2 ở vòng 1. Dùng cuboid **Shape** theo từng frame, kiểm trong bán kính ngang **50 m** tính theo tâm hộp. Dùng đúng năm lớp **Car, Truck, Bus, Pedestrian, Cyclist**. Đối chiếu Perspective, Top, Side, Front và camera cùng frame.

| Rule ID | Tiêu chí gán và kiểm |
| --- | --- |
| [R-BFTS-01] Che khuất | Bật `occluded` khi xác định vật bị một vật khác che một phần. So camera và LiDAR để tìm vật che và phần bị che. Hộp bao cả phần nhìn thấy và phần khuất có căn cứ suy ra. Ghi **E8 nhẹ** nếu cờ sai. |
| [R-BFTS-02] Vật thưa điểm | Dùng mốc quan sát khoảng **15–20% thể tích** theo Day 13. Khi thấy ít hơn, chỉ gán nếu camera cùng frame và vị trí cụm điểm đủ để suy ra lớp và hộp. Hộp có **dưới 5 điểm** cần xem lại. Ghi **E6 chính** khi xác minh hộp ma. Vật đủ điều kiện mà thiếu hộp là **E5 nặng** ở ≤30 m, **E5 chính** ở trên 30 đến 50 m. |
| [R-BFTS-03] Hướng đầu xe | Căn mũi tên hộp về đầu xe trên Top, đối chiếu đèn pha, kính lái hoặc đèn hậu trên camera. Dùng góc lệch nhỏ nhất theo vòng 360°. **≤30°** đạt, **>30° đến 90°** là **E1 chính**, **>90°** là **E1 nặng**. |
| [R-BFTS-04] Đáy chạm đường | Kiểm ở Side hoặc Front. Căn đáy `z − h/2` theo mặt đường ngay dưới vật. Hộp lơ lửng hoặc chìm **quá 0,30 m** là **E2 chính**. Nếu thiếu điểm nền để đo, ghi ca chờ phân xử. |
| [R-BFTS-05] Phân lớp Car/Truck | Kiểm thân xe trên camera. Bán tải có thùng hàng riêng và van thiết kế chở hàng là **Truck**. Sedan, SUV và van chở khách là **Car**. Với van, đối chiếu khoang hàng, cửa và dãy cửa sổ bên hông. Ghi **E4 chính** khi sai Car/Truck. |

**Kiểm lớp và hình học.** Xe buýt/xe khách gán **Bus**. Nhầm Bus/Truck là **E4 chính**. Người dắt xe gán **Pedestrian**. Người đang đi xe hai bánh gán một hộp **Cyclist** bao cả người và xe. Nhầm Pedestrian/Cyclist là **E4 nặng**. Đo dài, rộng, cao theo cụm điểm và đối chiếu Bảng 4.3 của Day 13. Lệch trên **15%** ở bất kỳ chiều nào hoặc ngoài dải tham chiếu là **E3 chính**. Tâm lệch rõ khỏi vật là **E7 chính** (dấu hiệu thường gặp **>0,30 m**).

**Ghi audit.** Mỗi lỗi một dòng trong `audit_log_r1.csv`. Ghi frame, ID ở snapshot đang kiểm nếu có, lớp, mã lỗi, mức, đã sửa hay chưa, nguồn (`PL`, `T`, `K1`) và bằng chứng quan sát. Ca còn mơ hồ ghi vị trí, Rule ID và lý do để nhóm phân xử. Thử áp dụng trên **2 frame** có pre-label trước khi chốt v0.

Tham chiếu [đề Day 24, mục T1 và 8.1](../docs/lab-day24.html#khuon-ma-loi) và guideline Day 13, mục 1–3.
