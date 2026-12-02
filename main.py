"""Write the houseplant's complaint to /output/entry.txt.

One line, in the plant's own voice, sent to its owner after a week
without water. Standard library only.
"""

import os

LINE = "I drank my own condensation on day three. On day seven, the fish tank started looking like a drink."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Fail loudly instead of writing a bad entry.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(
            f"entry is {len(LINE)} characters, must be 1-140: {LINE!r}"
        )
    if not LINE.strip():
        raise SystemExit("entry is only white space")
    if LINE != LINE.strip():
        raise SystemExit("entry has leading/trailing white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
