"""Print an alarm clock's text after the fifth snooze."""

import os

ENTRY = (
    "Five snoozes: last night you set me like a drill sergeant; "
    "now you're negotiating with a blanket while your 9 a.m. leaves without you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
