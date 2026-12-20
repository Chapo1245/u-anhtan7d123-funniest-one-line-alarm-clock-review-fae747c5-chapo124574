import os

ENTRY = (
    "Bought it for the soft bedside glow; kept it because its 6:30 shriek "
    "makes the smoke alarm sound like it's clearing its throat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
