"""Write the single unsent line to the boss into entry.txt."""

import os

LINE = (
    "Stop calling my spreadsheet 'our analysis' in the meeting — "
    "the only cell you touched was the one that broke the totals."
)


def main():
    # Gate: exactly one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
