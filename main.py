"""Write one brutally honest restart-required popup line to the output dir."""

import os
from pathlib import Path

LINE = (
    "Restart in 10:00 — 9:41 — 7:12. Yes, the countdown speeds up when "
    "you reach for the mouse — mid-demo, boss watching. "
    "[Restart now] [Save faster]"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
