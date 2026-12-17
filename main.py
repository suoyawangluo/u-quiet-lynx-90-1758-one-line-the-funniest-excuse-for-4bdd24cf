import os

LINE = (
    "Sorry I'm late: my cat sat on my keys, then my shoes, then my will "
    "to leave — forty minutes of negotiations, and I lost all three."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
