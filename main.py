"""One-line excuse for oversleeping, written to /output/entry.txt."""

import os

EXCUSE = (
    "My cat sat on my phone, snoozed the alarm with her butt, "
    "and billed me nine minutes of purring."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
