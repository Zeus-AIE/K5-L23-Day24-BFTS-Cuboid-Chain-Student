"""Run checks and reports for the BFTS snapshots that are available locally."""

import argparse
import csv
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
REVIEW_STAGES = ("T", "K1", "K2")


def run(*args, check=True):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, args)], cwd=ROOT, check=check)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", required=True, type=Path)
    parser.add_argument("--out", type=Path, default=ROOT / "local" / "bfts_review")
    args = parser.parse_args()
    data = args.data_vf.resolve()
    if not any(data.glob("sequence_*/lidar/*.bin")):
        parser.error("Thư mục Data-VF thiếu sequence_*/lidar/*.bin")

    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    results = ROOT / "ket-qua"
    checks = results / "checks.py"
    snapshots = results / "snapshots"
    with (results / "schedule.csv").open(encoding="utf-8-sig", newline="") as handle:
        parts = [row["lat"] for row in csv.DictReader(handle)]

    for part in parts:
        initial = snapshots / f"r0_{part}.csv"
        if initial.is_file():
            run(checks, initial, "--data-vf", data, "--out", out / f"flags_r0_{part}.csv")

    for round_number in (1, 2):
        schedule = results / ("schedule.csv" if round_number == 1 else "schedule_r2.csv")
        audit = results / f"audit_log_r{round_number}.csv"
        missing = []
        for part in parts:
            for stage in REVIEW_STAGES:
                snapshot = snapshots / f"r{round_number}_{part}_{stage}.csv"
                if snapshot.is_file():
                    run(checks, snapshot, "--data-vf", data, "--out", out / f"flags_{snapshot.name}")
                else:
                    missing.append(snapshot.name)

        if not audit.is_file():
            missing.append(audit.name)
        if not schedule.is_file():
            missing.append(schedule.name)
        if missing:
            print(f"Vòng {round_number} còn thiếu {len(missing)} đầu vào. Chưa tính precision và recall.", flush=True)
            continue

        run("scripts/script_eval.py", checks, audit, "--snapshots", snapshots, "--schedule", schedule,
            "--data-vf", data, "--round", round_number, "--flags-out", out / f"flags_eval_r{round_number}.csv",
            "--out", out / f"script_eval_r{round_number}.json")
        run("scripts/audit_report.py", audit, "--schedule", schedule, "--out", out / f"audit_report_r{round_number}.json")

    print(f"Đã lưu kết quả tự động tại {out}.", flush=True)
    status = run("-m", "labkit", "--checkpoint", "submit", check=False)
    if status.returncode:
        print("Hồ sơ còn thiếu các mục do labkit liệt kê.", flush=True)
    return status.returncode


if __name__ == "__main__":
    sys.exit(main())
