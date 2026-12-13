"""Entry for make.fun competition."""

ENTRY = "Great graphics, terrible battery life, no save points, and the tutorial ends before anyone explains taxes. ★★☆☆☆"
MAX_CHARS = 180
MAX_WORDS = 25


def validate():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(ENTRY)}")
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError(f"Entry exceeds {MAX_WORDS} words: {len(ENTRY.split())}")


def main():
    import os
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
