"""Transfer a review snapshot between local CVAT tasks while preserving its box IDs."""

import argparse
import csv
import getpass
import hashlib
import json
import math
import os
from pathlib import Path
import re

from cvat_sdk import make_client, models

from prelabel import CLASSES, FIELDS, read_snapshot


ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"[A-Za-z0-9_-]+")


def predecessor(round_number, part, stage):
    if stage == "T":
        return f"r0_{part}" if round_number == 1 else f"r1_{part}_K2"
    return f"r{round_number}_{part}_{'T' if stage == 'K1' else 'K1'}"


def label_specs(labels):
    specs = {label.name: (label.id, next((a.id for a in label.attributes if a.name == "pp_id"), None))
             for label in labels}
    if set(specs) != CLASSES or any(spec is None for _, spec in specs.values()):
        raise ValueError("Task cần năm lớp Day 14 với thuộc tính văn bản pp_id")
    return specs


def import_requests(boxes, frames, labels):
    specs = label_specs(labels)
    requests, seen = [], set()
    for b in boxes:
        key = b["frame"], b["id"]
        values = [b[k] for k in ("x", "y", "z", "l", "w", "h", "yaw")]
        if (key in seen or not ID.fullmatch(b["id"]) or b["frame"] not in frames or b["cls"] not in specs
                or not all(map(math.isfinite, values)) or min(values[3:6]) <= 0 or b["occluded"] not in {"0", "1"}):
            raise ValueError(f"Hộp không hợp lệ hoặc lệch lịch: {key}")
        seen.add(key)
        label_id, spec_id = specs[b["cls"]]
        x, y, z, length, width, height, yaw = values
        requests.append(models.LabeledShapeRequest(type="cuboid", frame=frames.index(b["frame"]),
            label_id=label_id, occluded=b["occluded"] == "1", points=[x, y, z, 0., 0., yaw, length, width, height] + [0.] * 7,
            attributes=[models.AttributeValRequest(spec_id=spec_id, value=b["id"])]))
    return requests


def map_imported_ids(shapes, frames, labels):
    specs = {label_id: spec_id for label_id, spec_id in label_specs(labels).values()}
    mapping, seen = {}, set()
    for shape in shapes:
        if not 0 <= shape.frame < len(frames) or shape.label_id not in specs:
            raise ValueError("Task trả về frame hoặc lớp ngoài phạm vi")
        frame = frames[shape.frame]
        stable = next((a.value for a in shape.attributes if a.spec_id == specs[shape.label_id]), "")
        key = f"{frame}/{shape.id}"
        if not ID.fullmatch(stable) or key in mapping or (frame, stable) in seen:
            raise ValueError(f"Thiếu hoặc trùng ID bàn giao ở {key}")
        mapping[key] = stable
        seen.add((frame, stable))
    return mapping


def export_rows(shapes, frames, labels, mapping, stage):
    label_names = {label.id: label.name for label in labels}
    rows, seen = [], set()
    for shape in shapes:
        if (shape.type.value != "cuboid" or len(shape.points) != 16 or not 0 <= shape.frame < len(frames)
                or shape.label_id not in label_names):
            raise ValueError(f"Shape ngoài quy ước Day 24: {shape.id}")
        x, y, z, rx, ry, yaw, length, width, height = shape.points[:9]
        if (not all(map(math.isfinite, shape.points[:9])) or abs(rx) > 1e-6 or abs(ry) > 1e-6
                or min(length, width, height) <= 0):
            raise ValueError(f"Cuboid không hợp lệ: {shape.id}")
        frame = frames[shape.frame]
        stable = mapping.get(f"{frame}/{shape.id}", f"{stage.replace('_', '-')}-{shape.id}")
        if (frame, stable) in seen:
            raise ValueError(f"ID trùng ở {frame}/{stable}")
        seen.add((frame, stable))
        rows.append((frame, stable, label_names[shape.label_id], x, y, z, length, width, height, yaw % math.tau,
                     int(shape.occluded)))
    return sorted(rows)


def scheduled_frames(round_number, part):
    schedule = ROOT / "ket-qua" / ("schedule.csv" if round_number == 1 else "schedule_r2.csv")
    with schedule.open(encoding="utf-8-sig", newline="") as stream:
        matches = [row["frames"].split() for row in csv.DictReader(stream) if row["lat"] == part]
    if len(matches) != 1 or len(set(matches[0])) != 6 or len(matches[0]) != 6:
        raise ValueError(f"Không tìm thấy đúng 6 frame cho {part} trong {schedule.name}")
    return set(matches[0])


def transfer(args):
    stage = f"r{args.round}_{args.part}_{args.stage}"
    snapshots = ROOT / "ket-qua" / "snapshots"
    previous = snapshots / f"{predecessor(args.round, args.part, args.stage)}.csv"
    output = snapshots / f"{stage}.csv"
    sidecar = ROOT / "local" / "handoff" / f"{stage}.json"
    if output.exists():
        raise ValueError(f"{output.name} đã có. Giữ snapshot đã bàn giao và chọn lượt tiếp theo.")
    expected = scheduled_frames(args.round, args.part)
    record = {"task": args.task, "host": args.host.rstrip("/"), "snapshot": previous.name,
              "sha256": hashlib.sha256(previous.read_bytes()).hexdigest()}
    password = os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT: ")
    with make_client(args.host, credentials=(args.user, password)) as client:
        task = client.tasks.retrieve(args.task)
        frames = [Path(f.name).stem.removesuffix("_pcd") for f in task.get_meta().frames]
        if len(frames) != 6 or set(frames) != expected:
            raise ValueError(f"Task cần đúng 6 frame của {args.part} theo lịch")
        labels = task.get_labels()
        annotation = task.get_annotations()
        if annotation.tracks or annotation.tags:
            raise ValueError("Task bàn giao dùng cuboid Shape")
        if args.action == "import":
            if sidecar.exists() or annotation.shapes:
                raise ValueError("Cần task trống và chưa nhập lượt này")
            boxes = read_snapshot(previous)
            requests = import_requests(boxes, frames, labels)
            if requests:
                task.update_annotations(models.PatchedLabeledDataRequest(shapes=requests))
            stored = map_imported_ids(task.get_annotations().shapes, frames, labels)
            observed = {(k.split("/")[0], stable) for k, stable in stored.items()}
            if observed != {(b["frame"], b["id"]) for b in boxes}:
                raise ValueError("CVAT chưa lưu đủ ID đầu vào")
            sidecar.parent.mkdir(parents=True, exist_ok=True)
            with sidecar.open("x", encoding="utf-8") as stream:
                json.dump(dict(record, ids=stored), stream, indent=2)
            print(f"Đã nhập {len(stored)} hộp từ {previous.name}. Bảng ID đã lưu ở {sidecar}.")
        else:
            saved = json.loads(sidecar.read_text(encoding="utf-8"))
            if any(saved.get(k) != v for k, v in record.items()):
                raise ValueError("Task hoặc snapshot đầu vào đã đổi sau khi nhập")
            rows = export_rows(annotation.shapes, frames, labels, saved["ids"], stage)
            with output.open("x", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(FIELDS)
                writer.writerows(rows)
            print(f"Đã xuất {len(rows)} hộp vào {output}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("import", "export"))
    parser.add_argument("--round", type=int, choices=(1, 2), required=True)
    parser.add_argument("--part", choices=tuple(f"L{i}" for i in range(1, 6)), required=True)
    parser.add_argument("--stage", choices=("T", "K1", "K2"), required=True)
    parser.add_argument("--task", type=int, required=True)
    parser.add_argument("--host", default="http://localhost:8080")
    parser.add_argument("--user", required=True)
    args = parser.parse_args()
    try:
        transfer(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
