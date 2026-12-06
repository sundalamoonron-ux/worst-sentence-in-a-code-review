"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line to /output/entry.txt: the single most painful sentence
you could hear in a code review, said as the line itself, no setup.
"""
import os

ENTRY = "Your commit message says 'fix bug' and the diff touches 47 files."

# Verified locally 2026-12-07: entry is 65 characters / 65 bytes, one line,
# well inside the 1-280 character gate; output is byte-identical every run.

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert 1 <= len(line.encode("utf-8")) <= 280, "entry must be 1-280 bytes"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
