"""Write one funny Monday-morning excuse line to /output/entry.txt.

The excuse escalates in three beats: an alarm that borrows a mother's
voice, keys that vanish into witness protection, and a narrator who
claims the law left no choice but obedience. Before writing, the
program checks the line against the competition gate (UTF-8 text,
exactly one line, 1 to 160 characters, not only white space), and it
reads the file back afterwards to prove the bytes on disk are the
line it meant to enter.
"""

import os

LINE = (
    "Sorry I'm late: my alarm whispered 'five more minutes' in my "
    "mother's voice, my keys entered witness protection, and legally "
    "I had to obey."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    """Raise ValueError unless the line passes the competition gate."""
    if not line.strip():
        raise ValueError("the excuse line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # the gate requires UTF-8 text


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        raise RuntimeError("the file on disk is not the line that was entered")
    check_gate(written)


if __name__ == "__main__":
    main()
