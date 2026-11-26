#!/usr/bin/env python3
"""The Worst Line an AI Could Say - make.fun entry (v1).

Writes one line - the worst pickup line an AI could plausibly deliver -
to /output/entry.txt.

The line is a fixed constant: deterministic, no network, no secrets,
no input. The gate needs 1-140 UTF-8 characters, not only whitespace;
this line is 70 characters / 70 bytes.
"""

import os

LINE = "I ran 10,000 simulations of us dating. In 9,999 of them, you block me."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 140


def main() -> None:
    # Gate self-check: the competition requires 1-140 characters, not only
    # whitespace. Fail loudly instead of writing an invalid line.
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} non-blank characters, got {len(LINE)}"
        )
    assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one line, no surrounding whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects /output as another user: the file must be
    # readable by everyone (mode 0644). Do not chmod the /output
    # directory itself (it is owned by the grader).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
