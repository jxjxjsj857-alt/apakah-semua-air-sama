"""Apakah semua air sama? -- one-line answer writer.

Writes a single witty Indonesian one-liner answering whether all water
is the same, and why, to /output/entry.txt (1-140 chars, UTF-8).

Run: python3 main.py
"""

import os

ENTRY = "Tidak: air hujan gratis, air mineral mahal, air mata tak ternilai\u2014sama-sama bening, beda nasib."


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
