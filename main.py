"""Write the three-hundred-twenty-third reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My wig maker read your text at mirror, told 12 heads, "
    "and now I'm styled silence."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
