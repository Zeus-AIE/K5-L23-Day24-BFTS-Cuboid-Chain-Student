# QC lượt K2 của L5 · Vòng 2

M1 kiểm bản K1 trong task CVAT local 7. Đối chiếu Top với cam05 và cam09 để sửa hướng hộp `s05f03/2586` theo đầu xe. Bản K2 giữ 77 hộp và toàn bộ ID trên 6 frame. [Audit K2](r2_L5_K2.csv)

Cổng QC sau khi xuất ghi 24 cờ, gồm 23 `R_CENTER` và một `R_DAY`. Hộp `s05f03/2586` có cờ tâm, nhưng ảnh cho thấy hình chiếu vẫn bao thân xe. Hai camera của `s04f18/2559` cũng cho thấy hộp bao thân xe trong khi LiDAR tập trung ở một đầu và một mặt. Giữ tâm ở các ca chưa đủ bằng chứng để dịch hộp.

**Ca `s03f52/2534` vẫn chờ phân xử.** Cam05 và cam06 chỉ thấy nóc xe sau dải cây. Lát cắt LiDAR thiếu mặt đường ngay dưới xe, nên giữ đáy và `occluded=1`. Nếu đưa hộp này vào mẫu QC5, ghi `ambiguous_pending=yes` khi chưa phân xử xong.
