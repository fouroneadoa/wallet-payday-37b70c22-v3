"""Your Wallet the Day After Payday: One Honest Line (v3).

Writes the single entry line to entry.txt in the grader output dir.
Standard library only.
"""
import os

ENTRY = (
    "Your $41.86 'one small treat' was a cheese wheel, so I froze "
    "your card in the ice tray and dinner is still thawing."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
