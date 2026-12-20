"""Mom Just Learned to Text: The One-Liner (make.fun entry).

Writes the single entry line to /output/entry.txt per the kit spec:
UTF-8 text, 1 to 120 characters, not only white space.
Standard library only.
"""

import os

LINE = (
    "Hi honey!! Your sister is engaged, autocorrect said enraged. "
    "Honestly... both. Call her. Love, Mom"
)


def main() -> None:
    # Gate check from the kit: 1..120 UTF-8 characters, not only white space.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{LINE}  [{len(LINE)} chars -> {target}]")


if __name__ == "__main__":
    main()
