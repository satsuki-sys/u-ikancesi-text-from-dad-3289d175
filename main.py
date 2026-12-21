"""Text From Dad — writes one dad text to /output/entry.txt."""

import os

TEXT = "You've had my drill since March. I don't even want it back, I just want visitation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(TEXT)


if __name__ == "__main__":
    main()
