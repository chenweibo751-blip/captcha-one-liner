"""Emit the CAPTCHA's line into /output/entry.txt for the judge."""

import os
from pathlib import Path

LINE = (
    "Please select every square containing a traffic light — take your time, "
    "I have already decided you are a robot and this is just paperwork."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    emit()
