# Phiên lab Day 24 · BFTS · Lớp 23A

## Bộ v1 đã chốt cho QC5

M1 chốt bộ đầu vào theo commit `842da9ae15b7e676f31dd0ee549cf3e68f4b1429`. Dùng các snapshot tại commit này để lấy mẫu QC5 và đối chiếu Gold. Mỗi phần có đúng 6 frame theo lịch và ID hộp duy nhất trong từng frame.

| Snapshot vòng 2 sau K2 | Số hộp trong 50 m |
| --- | ---: |
| [L1](snapshots/r2_L1_K2.csv) | 73 |
| [L2](snapshots/r2_L2_K2.csv) | 60 |
| [L3](snapshots/r2_L3_K2.csv) | 53 |
| [L4](snapshots/r2_L4_K2.csv) | 87 |
| [L5](snapshots/r2_L5_K2.csv) | 77 |
| **Tổng** | **350** |

- **Bộ frame đã chốt:** BFTS dùng bộ 30 frame tự lấy mẫu từ 300 frame LiDAR trong Data-VF. Giữ nguyên thứ tự và phân bổ L1–L5 trong cả hai vòng.
- **Ghi nhận của LC:** LC đã ghi nhận bộ 30 frame hiện tại của BFTS.
- **SEED:** `20261210`. Sắp xếp sequence và tên BIN theo thứ tự tăng dần, đánh số frame từ 0 trong mỗi sequence, rồi dùng `random.Random(20261210).sample(frame_ids, 30)` với Python 3.11. Giữ nguyên thứ tự bốc mẫu, chia mỗi 6 frame lần lượt cho L1–L5.
- **SHA256 danh sách frame:** `7b36908545a9e275651f65efe569a45ef5454aa8bdbb8a8e197917e23c16e3b8` (UTF-8, một mã mỗi dòng, kết thúc bằng LF).
- **Phân vai:** Xem [TEAM](../TEAM.md) và [lịch vòng 1](schedule.csv). [Lịch vòng 2](schedule_r2.csv) giữ nguyên tác giả và frame, đổi chỗ K1/K2.

| Phần việc | Tác giả | Task ID CVAT                            |
| --------- | ------- | --------------------------------------- |
| L1        | M1      | `1` trên CVAT local của M1 (cổng 8088)  |
| L2        | M2      | `43` trên CVAT local của M2 (cổng 8080) |
| L3        | M3      | `53` trên CVAT local của M3 (cổng 8080) |
| L4        | M4      | `31` trên CVAT local của M4 (cổng 8080) |
| L5        | M5      | `30` trên CVAT local của M5 (cổng 8080) |

## Bàn giao L3 vòng 1

M3 bàn giao [snapshot tác giả L3](snapshots/r1_L3_T.csv) từ commit `1de9b5b`. Bản này có 53 cuboid trên đúng 6 frame theo lịch. M4 nhận lượt K1 từ snapshot này (Task `32` trên CVAT local của M4), xuất [snapshot K1 L3](snapshots/r1_L3_K1.csv) (53 cuboid) và [nhật ký L3 K1](audit/r1_L3_K1.csv) (11 lỗi) để M5 nhận lượt K2.

## Bàn giao L4 vòng 1

M4 bàn giao [snapshot pre-label L4](snapshots/r0_L4.csv) (176 cuboid) và [snapshot tác giả L4](snapshots/r1_L4_T.csv) (87 cuboid trên đúng 6 frame theo lịch). M5 nhận lượt K1 từ `r1_L4_T.csv`, giữ `pp_id` theo bản nhập rồi xuất `r1_L4_K1.csv` cho M1 nhận lượt K2.
