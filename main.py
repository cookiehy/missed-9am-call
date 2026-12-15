"""Write the one-line excuse for missing the 9 AM call to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I missed the 9 AM call — dressed, caffeinated, waiting "
    "for the invite to start itself. That was my job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
