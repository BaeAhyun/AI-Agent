import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    command = [sys.executable, "-m", "pytest", str(ROOT / "backend" / "tests")]
    if args.dry_run:
        print(" ".join(command))
        return 0
    result = subprocess.run(command, cwd=ROOT / "backend", check=False)
    report_dir = ROOT / "reports"
    report_dir.mkdir(exist_ok=True)
    summary = {
        "AT-01~AT-10": "PASS" if result.returncode == 0 else "FAIL",
        "exit_code": result.returncode,
    }
    (report_dir / "acceptance-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())

