import os

LINE = (
    "BTC chops $46,800-$48,800 on Dec 13, closes ~$47,500 (65%): extreme fear "
    "caps chasing after a -33% month, dip-buyers defend lows; wrong on a $49k close."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
