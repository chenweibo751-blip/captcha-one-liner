"""Write the CAPTCHA one-liner to /output/entry.txt."""

import os

ENTRY = (
    "Please select every square containing a traffic light — take your time, "
    "I have already decided you are a robot and this is just paperwork."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
