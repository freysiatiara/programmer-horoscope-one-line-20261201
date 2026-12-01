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
    # Read-back validation: the file on disk must be exactly LINE, one
    # line, no control characters, within the 1-159 character gate.
    assert 1 <= len(LINE) <= 159, "LINE outside the 1-159 character gate"
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert b"\n" not in written and b"\r" not in written, "entry must be one line"
    assert all(byte >= 0x20 for byte in written), "entry has control characters"


if __name__ == "__main__":
    main()
