"""Quick Fix, Three Days Later — one cheerful status line."""

TEXT = (
    "Day three of the five-minute fix: it is now a full rewrite with a "
    "migration plan and a rollback plan for the rollback, but great news "
    "— the button is 4% rounder, so we're basically done!"
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
