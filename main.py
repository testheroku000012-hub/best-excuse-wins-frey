"""Best Excuse Wins entry: one deterministic line to /output/entry.txt."""

import os

LINE = (
    "I missed the deadline because I set three alarms for it, "
    "and each one assumed the other two had it handled."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
