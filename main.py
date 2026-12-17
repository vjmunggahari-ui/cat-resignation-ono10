"""The Cat's One-Line Resignation Letter.

Writes a single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output).
Deterministic: no network, no randomness, no clock.
"""

import os

LINE = (
    "Dear Human Resources, I resign: nine lives, zero promotions, "
    "and the 6 a.m. wake-up service remains entirely unthanked."
)


def main() -> None:
    # Self-check: exact text, one line, within the 25-word / 180-char gate.
    assert LINE == (
        "Dear Human Resources, I resign: nine lives, zero promotions, "
        "and the 6 a.m. wake-up service remains entirely unthanked."
    )
    assert "\n" not in LINE
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) + 1 <= 180  # +1 for the trailing newline

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
