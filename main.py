"""One-star review of Earth from a disappointed alien tourist.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-250 characters, at most two sentences.
"""

import os

ENTRY = (
    "The locals queue for coffee, apologise to furniture, "
    "and call a 40-minute delay 'on time'. "
    "One star \u2014 my luggage is still in orbit, and so is my patience."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 250, "entry must be 1-250 characters"
    assert ENTRY.count(".") <= 2, "entry must be at most two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
