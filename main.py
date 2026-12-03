"""Late Again: Funniest One-Line Excuse.

Writes a single original one-line excuse (under 160 characters) to
``$MAKEFUN_OUTPUT_DIR/entry.txt``. Deterministic: the same bytes on every run.
Python 3.13 standard library only.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 the council resurfaced my street overnight "
    "and painted my car into the new road markings."
)


def main() -> None:
    # No trailing newline: the gate counts the file's characters, so the
    # file holds exactly the excuse line and nothing else.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
