"""Funniest One-Line Programmer Horoscope — entry writer.

Writes a single horoscope line to /output/entry.txt (or the path in
ENTRY_OUTPUT for local verification). Stdlib only.
"""

import os

LINE = "Your forecast: the bug you closed as 'cannot reproduce' will reproduce itself in front of the whole company on demo day."

OUTPUT_PATH = "/output/entry.txt"


def main():
    path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
