import os

LINE = (
    "Sorry I'm late — my houseplant staged an intervention about my "
    "screen time, and leaving mid-speech would have proved its point."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
