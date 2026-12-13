import os

LINE = (
    "My toddler hid my left shoe, ransomed it for 3 raisins, "
    "then raised the price when I reached for my wallet."
)


def main():
    # One deadpan excuse, written exactly as judged.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
